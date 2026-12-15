"""Gera a legenda (.srt) em frases curtas, no tempo da fala. Opcional: grava a legenda em cima do vídeo.

Uso:
  python3 legenda.py --video final.mp4 --saida pasta                       → pasta/<nome>.srt  (o vídeo já está cortado)
  python3 legenda.py --video bruto.mp4 --cortes pasta/cortes.json --saida pasta   → legenda já no tempo do vídeo CORTADO
  ... --queimar final.mp4      grava a legenda no vídeo → pasta/<nome>-legendado.mp4
Ajustes: --palavras 4 (máximo por legenda) · --letras 22 · --corrigir "onthaime=OnTime" "claudi=Claude" (troca palavra que o transcritor errou)
"""
import argparse, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frases import frases, grava_srt
from transcreve import duracao, norm, palavras


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True); ap.add_argument("--saida", required=True); ap.add_argument("--cortes")
    ap.add_argument("--palavras", type=int, default=4); ap.add_argument("--letras", type=int, default=22)
    ap.add_argument("--corrigir", nargs="*", default=[]); ap.add_argument("--queimar"); ap.add_argument("--idioma", default="pt")
    ap.add_argument("--tamanho", type=int, default=13, help="tamanho da letra da legenda gravada no vídeo")
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    if a.cortes:
        d = json.load(open(a.cortes, encoding="utf-8")); fora = set(d.get("fora", []))
        pal = [p for i, p in enumerate(d["palavras"]) if i not in fora]; trechos = d["manter"]
    else:
        pal, trechos = palavras(a.video, a.saida, a.idioma), None
    troca = {norm(x.split("=")[0]): x.split("=", 1)[1] for x in a.corrigir if "=" in x}
    for p in pal:
        if norm(p["w"]) in troca:
            p["w"] = troca[norm(p["w"])] + (re.search(r"[.,!?;:…]*$", p["w"]).group(0))
    leg = frases(pal, trechos, a.palavras, a.letras)
    srt = grava_srt(leg, os.path.join(a.saida, os.path.splitext(os.path.basename(a.video))[0] + ".srt"))
    print(f"{len(leg)} legendas → {srt}")
    for L in leg[:8]:
        print(f"  {L['ini']:6.2f}–{L['fim']:6.2f}  {L['texto']}")
    if a.queimar:
        out = os.path.join(a.saida, os.path.splitext(os.path.basename(a.queimar))[0] + "-legendado.mp4")
        caminho = srt.replace("\\", "/").replace(":", "\\:").replace("'", "\\'")
        estilo = f"FontName=Arial,FontSize={a.tamanho},Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=60"
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.queimar, "-vf", f"subtitles='{caminho}':force_style='{estilo}'",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", out], capture_output=True, text=True)
        print(f"vídeo legendado: {out} ({duracao(out):.1f} s)" if os.path.exists(out) and os.path.getsize(out) > 1000 else
              "não consegui gravar a legenda no vídeo (o seu ffmpeg pode estar sem o filtro 'subtitles'); o .srt está pronto para usar no editor. " + r.stderr[-300:])


if __name__ == "__main__":
    main()
