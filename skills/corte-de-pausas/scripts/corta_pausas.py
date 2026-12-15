"""Corta um vídeo de fala: tira as pausas, a palavra travada e a frase repetida (fica sempre a ÚLTIMA versão).

Uso:
  python3 corta_pausas.py --video bruto.mp4 --saida pasta            → pasta/cortes.json + pasta/cortes.txt (relatório para revisar)
  python3 corta_pausas.py --video bruto.mp4 --saida pasta --render   → também grava pasta/<nome>-cortado.mp4
  ... --remover 12.4-15.0 31.2-33.9      tira também essas faixas (segundos do bruto), depois de ler o relatório
Ajustes: --folga 0.06 (respiro em volta da fala) · --pausa-max 0.12 (pausa que sobra entre palavras) ·
         --sim 0.6 (quão parecidas duas frases precisam ser para contar como repetição) · --ruido -35dB (ambiente barulhento: -30dB)
"""
import argparse, difflib, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from transcreve import duracao, extrai_wav, norm, palavras, sh, silencios


def frases(pal, sil, gap=0.35):
    """Agrupa as palavras em frases separadas por silêncio maior que `gap` ou por ponto final."""
    longos = [(a, b) for a, b in sil if b - a >= gap]
    out, cur = [], []
    for i, p in enumerate(pal):
        cur.append(i)
        prox = pal[i + 1]["ini"] if i + 1 < len(pal) else None
        if p["w"].endswith((".", "?", "!")) or prox is None or any(p["fim"] - 0.05 <= a and b <= prox + 0.05 for a, b in longos):
            out.append(cur); cur = []
    return out


def parecida(a, b):
    """Quanto a frase A se parece com o começo da frase B (quem erra costuma recomeçar igual)."""
    a, b = [x for x in map(norm, a) if x], [x for x in map(norm, b) if x]
    if not a or not b:
        return 0.0
    return max(difflib.SequenceMatcher(None, a, b).ratio(), difflib.SequenceMatcher(None, a, b[:len(a) + 2]).ratio())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True); ap.add_argument("--saida", required=True)
    ap.add_argument("--folga", type=float, default=0.06); ap.add_argument("--pausa-max", type=float, default=0.12)
    ap.add_argument("--sim", type=float, default=0.6); ap.add_argument("--ruido", default="-35dB")
    ap.add_argument("--janela", type=int, default=3, help="quantas frases à frente procurar a repetição")
    ap.add_argument("--remover", nargs="*", default=[]); ap.add_argument("--idioma", default="pt")
    ap.add_argument("--render", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    pal = palavras(a.video, a.saida, a.idioma)
    wavp = os.path.join(a.saida, "_audio.wav"); extrai_wav(a.video, wavp)
    dur = duracao(wavp); sil = silencios(wavp); fr = frases(pal, sil)
    removidos, fora = [], set()
    # 1) frase repetida: a frase tem uma versão parecida logo depois → sai a anterior, fica a última
    for k, f in enumerate(fr):
        ws = [pal[i]["w"] for i in f]
        for j in range(k + 1, min(len(fr), k + 1 + a.janela)):
            if parecida(ws, [pal[i]["w"] for i in fr[j]]) >= a.sim:
                fora.update(f)
                removidos.append({"ini": pal[f[0]]["ini"], "fim": pal[f[-1]]["fim"], "motivo": "frase repetida (fica a última versão)", "texto": " ".join(ws)})
                break
    # 2) recomeço sem pausa: a mesma sequência de 3 palavras aparece de novo logo adiante → sai do 1º começo até o recomeço
    nw = [norm(p["w"]) for p in pal]; i = 0
    while i < len(pal) - 3:
        if i in fora or not nw[i]:
            i += 1; continue
        achou = None
        for j in range(i + 1, min(len(pal) - 2, i + 31)):
            if all(nw[i + k] == nw[j + k] and nw[i + k] for k in range(3)) and not any(x in fora for x in range(j, j + 3)):
                achou = j
        if achou:
            fora.update(x for x in range(i, achou) if x not in fora)
            removidos.append({"ini": pal[i]["ini"], "fim": pal[achou - 1]["fim"], "motivo": "recomeço (fica a última tentativa)", "texto": " ".join(pal[x]["w"] for x in range(i, achou))})
            i = achou
        else:
            i += 1
    # 3) faixas que a pessoa mandou tirar depois de ler o relatório
    for faixa in a.remover:
        r0, r1 = [float(x) for x in faixa.split("-")]
        ids = [k for k, p in enumerate(pal) if r0 <= (p["ini"] + p["fim"]) / 2 <= r1]
        fora.update(ids)
        removidos.append({"ini": r0, "fim": r1, "motivo": "pedido na revisão", "texto": " ".join(pal[k]["w"] for k in ids)})
    # 4) palavra travada ("pa- para") e palavra dita duas vezes seguidas ("que que")
    for i in range(len(pal) - 1):
        if i in fora:
            continue
        w, nx = norm(pal[i]["w"]), norm(pal[i + 1]["w"])
        if pal[i]["w"].endswith("-") or (w and len(w) < len(nx) and nx.startswith(w) and len(w) <= 4):
            fora.add(i); removidos.append({"ini": pal[i]["ini"], "fim": pal[i]["fim"], "motivo": "palavra travada", "texto": pal[i]["w"]})
        elif w and w == nx and len(w) > 2:
            fora.add(i); removidos.append({"ini": pal[i]["ini"], "fim": pal[i]["fim"], "motivo": "palavra repetida", "texto": pal[i]["w"]})
    # 5) blocos de fala de verdade (entre as pausas do áudio): todo corte cai numa pausa real, nunca no meio de uma sílaba
    blocos, t = [], 0.0
    for s0, s1 in silencios(wavp, ruido=a.ruido, minimo=0.1):
        if s0 > t:
            blocos.append([t, s0])
        t = max(t, s1)
    if dur > t:
        blocos.append([t, dur])
    dono = {}
    for i, p in enumerate(pal):                                 # cada palavra vai para o bloco de fala mais próximo
        m = (p["ini"] + p["fim"]) / 2; melhor, dist = None, 1e9
        for k, (b0, b1) in enumerate(blocos):
            d = 0 if b0 <= m <= b1 else min(abs(m - b0), abs(m - b1))
            if d < dist:
                melhor, dist = k, d
        if melhor is not None and dist <= 1.5:
            dono.setdefault(melhor, []).append(i)
    manter = []
    for k, (b0, b1) in enumerate(blocos):
        ids = dono.get(k, []); bons = [i for i in ids if i not in fora]
        if not bons:
            continue                                            # respiração, ruído ou bloco inteiro removido
        if len(bons) == len(ids):
            pedacos = [[b0, b1]]
        else:                                                   # bloco misto: ficam só as sequências de palavras boas
            pedacos, cur = [], None
            for i in ids:
                if i in fora:
                    if cur:
                        pedacos.append(cur)
                    cur = None
                else:
                    ini = b0 if i == ids[0] else pal[i]["ini"]; fim = b1 if i == ids[-1] else pal[i]["fim"]
                    cur = [cur[0], fim] if cur else [ini, fim]
            if cur:
                pedacos.append(cur)
        for x, y in pedacos:
            x, y = max(0, x - a.folga), min(dur, y + a.folga)
            if manter and x - manter[-1][1] <= a.pausa_max:
                manter[-1][1] = y
            else:
                manter.append([x, y])
    os.remove(wavp)
    manter = [[round(x, 3), round(y, 3)] for x, y in manter if y - x > 0.08]
    total = sum(y - x for x, y in manter); texto = " ".join(p["w"] for i, p in enumerate(pal) if i not in fora)
    json.dump({"video": os.path.abspath(a.video), "manter": manter, "removidos": removidos, "palavras": pal, "fora": sorted(fora),
               "duracao_bruto": round(dur, 2), "duracao_final": round(total, 2), "texto_final": texto},
              open(os.path.join(a.saida, "cortes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(a.saida, "cortes.txt"), "w", encoding="utf-8") as f:
        f.write(f"Bruto {dur:.1f} s → final {total:.1f} s | {len(manter)} trechos | {len(removidos)} remoções\n\nO QUE SAIU E POR QUÊ\n")
        for r in sorted(removidos, key=lambda r: r["ini"]):
            f.write(f"[{r['ini']:7.2f}–{r['fim']:7.2f}] {r['motivo']}: {r['texto']}\n")
        f.write("\nTEXTO QUE FICOU, COM O TEMPO DO BRUTO (para pedir --remover ini-fim)\n")
        linha = []
        for k, p in enumerate(pal):
            if k not in fora:
                linha.append(p["w"] if len(linha) % 12 else f"\n[{p['ini']:.1f}] {p['w']}")
        f.write(" ".join(linha).strip() + "\n")
    print(open(os.path.join(a.saida, "cortes.txt"), encoding="utf-8").read()[:2500])
    if a.render:
        sel = "+".join(f"between(t,{x},{y})" for x, y in manter)
        out = os.path.join(a.saida, os.path.splitext(os.path.basename(a.video))[0] + "-cortado.mp4")
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vf", f"select='{sel}',setpts=N/FRAME_RATE/TB",
                            "-af", f"aselect='{sel}',asetpts=N/SR/TB", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], capture_output=True, text=True)
        print(f"vídeo cortado: {out} ({duracao(out):.1f} s)" if os.path.exists(out) else "o ffmpeg não gravou o vídeo: " + r.stderr[-400:])


if __name__ == "__main__":
    main()
