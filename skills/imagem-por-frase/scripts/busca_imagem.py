"""Busca e baixa imagens e vídeos de banco gratuito (Pixabay) para ilustrar cada frase do vídeo.

Chave gratuita: crie a conta em pixabay.com, pegue a chave em pixabay.com/api/docs e guarde de UM destes jeitos:
  - variável de ambiente PIXABAY_API_KEY, ou
  - arquivo de uma linha em ~/.pixabay_key
Dica: busque em INGLÊS (o acervo é muito maior). Traduza a IDEIA da frase, não a frase.

Uso:
  python3 busca_imagem.py video "sales chart growing" --n 6 --previa pasta/opcoes.jpg     → lista 6 opções + folha de miniaturas numeradas
  python3 busca_imagem.py video "sales chart growing" --baixar 2 --saida pasta            → baixa a opção 2
  python3 busca_imagem.py imagem "worried business owner" --vertical --sem-ia             → foto em pé, sem imagem gerada por IA
"""
import argparse, json, os, subprocess, sys, tempfile, urllib.parse, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (busca-imagem)"}


def abre(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)


def chave():
    k = os.environ.get("PIXABAY_API_KEY", "").strip()
    arq = os.path.expanduser("~/.pixabay_key")
    if not k and os.path.exists(arq):
        k = open(arq).read().strip().split("=")[-1].strip().strip('"')
    if not k:
        sys.exit("Falta a chave do Pixabay (gratuita): crie a conta em pixabay.com, copie a chave em pixabay.com/api/docs\n"
                 "e guarde na variável PIXABAY_API_KEY ou no arquivo ~/.pixabay_key (uma linha só).")
    return k


def busca(tipo, q, n, vertical, sem_ia, lang):
    base = "https://pixabay.com/api/videos/" if tipo == "video" else "https://pixabay.com/api/"
    p = {"key": chave(), "q": q, "per_page": 50, "safesearch": "true", "lang": lang}
    if tipo == "imagem":
        p["image_type"] = "photo"
        if vertical:
            p["orientation"] = "vertical"
    hits = json.load(abre(base + "?" + urllib.parse.urlencode(p))).get("hits", [])
    out = []
    for h in hits:
        if sem_ia and ("ai gener" in h.get("tags", "").lower() or "ai gerado" in h.get("tags", "").lower()):
            continue
        if tipo == "video":
            v = h["videos"].get("large") or {}
            if not v.get("url"):
                v = h["videos"]["medium"]
            if vertical and v.get("width", 0) > v.get("height", 0):
                continue
            out.append({"id": h["id"], "tags": h["tags"], "duracao": h["duration"], "w": v["width"], "h": v["height"], "url": v["url"],
                        "pagina": h["pageURL"], "thumb": (h["videos"].get("tiny") or {}).get("thumbnail")})
        else:
            out.append({"id": h["id"], "tags": h["tags"], "w": h["imageWidth"], "h": h["imageHeight"], "url": h.get("largeImageURL") or h["webformatURL"],
                        "pagina": h["pageURL"], "thumb": h.get("previewURL")})
        if len(out) >= n:
            break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tipo", choices=["video", "imagem"]); ap.add_argument("q")
    ap.add_argument("--n", type=int, default=6); ap.add_argument("--vertical", action="store_true"); ap.add_argument("--sem-ia", action="store_true")
    ap.add_argument("--lang", default="en"); ap.add_argument("--baixar", type=int, default=0); ap.add_argument("--saida", default="."); ap.add_argument("--previa", default="")
    a = ap.parse_args()
    res = busca(a.tipo, a.q, a.n, a.vertical, a.sem_ia, a.lang)
    if not res:
        print("nada encontrado: tente outra palavra (mais concreta, em inglês)"); return
    for i, r in enumerate(res, 1):
        print(f"{i}. #{r['id']} {str(r['duracao']) + ' s ' if a.tipo == 'video' else ''}{r['w']}×{r['h']} | {r['tags'][:90]}")
    if a.previa:
        tmp = tempfile.mkdtemp(); thumbs = []
        for i, r in enumerate(res, 1):
            dst = os.path.join(tmp, f"{i}.jpg")
            with abre(r.get("thumb") or r["url"]) as resp, open(dst, "wb") as f:
                f.write(resp.read())
            thumbs.append(dst)
        os.makedirs(os.path.dirname(os.path.abspath(a.previa)), exist_ok=True)
        if len(thumbs) == 1:
            cmd = ["ffmpeg", "-v", "error", "-y", "-i", thumbs[0], a.previa]
        else:
            cols = min(3, len(thumbs))
            filtros = "".join(f"[{i}:v]scale=320:320:force_original_aspect_ratio=decrease,pad=320:320:(ow-iw)/2:(oh-ih)/2[v{i}];" for i in range(len(thumbs)))
            layout = "|".join(f"{(i % cols) * 320}_{(i // cols) * 320}" for i in range(len(thumbs)))
            cmd = ["ffmpeg", "-v", "error", "-y"] + sum([["-i", t] for t in thumbs], []) + ["-filter_complex",
                   filtros + "".join(f"[v{i}]" for i in range(len(thumbs))) + f"xstack=inputs={len(thumbs)}:layout={layout}:fill=white", "-frames:v", "1", a.previa]
        subprocess.run(cmd)
        print(f"miniaturas: {a.previa} (ordem: da esquerda para a direita, de cima para baixo = 1 a {len(thumbs)}, {min(3, len(thumbs))} por linha)")
    if a.baixar:
        r = res[a.baixar - 1]
        ext = ".mp4" if a.tipo == "video" else os.path.splitext(urllib.parse.urlparse(r["url"]).path)[1] or ".jpg"
        os.makedirs(a.saida, exist_ok=True); dst = os.path.join(a.saida, f"pixabay_{r['id']}{ext}")
        with abre(r["url"]) as resp, open(dst, "wb") as f:
            f.write(resp.read())
        print(f"baixado: {dst}  (fonte: {r['pagina']})")


if __name__ == "__main__":
    main()
