"""Transforma palavras com tempo em legendas curtas (2 a 4 palavras), já no tempo do vídeo final. Sem dependências."""
import re

LIGA = {"e", "o", "a", "os", "as", "de", "da", "do", "das", "dos", "que", "um", "uma", "em", "no", "na", "nos", "nas",
        "com", "para", "pra", "por", "pelo", "pela", "se", "ao", "à", "é", "mais", "não", "seu", "sua", "meu", "minha"}


def tc(s):
    s = max(0.0, s); h, r = divmod(s, 3600); m, r = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(r):02d},{int(round((r - int(r)) * 1000)) % 1000:03d}"


def frases(palavras, trechos=None, max_pal=4, max_chars=22, pausa=0.35):
    """palavras = [{"w", "ini", "fim"}] no tempo do vídeo BRUTO. trechos = [[ini, fim], ...] que ficaram depois do corte
    (None = o vídeo não foi cortado). Palavra fora dos trechos é descartada. Devolve [{"ini", "fim", "texto"}]."""
    if trechos:
        cum, c = [], 0.0
        for a, b in trechos:
            cum.append((c, a, b)); c += b - a

        def seq(tb):
            for c0, a, b in cum:
                if a - 0.02 <= tb <= b + 0.02:
                    return c0 + min(max(tb, a), b) - a
            return None
    else:
        seq = lambda tb: tb
    ws = []
    for p in palavras:
        a, b = seq(p["ini"]), seq(p["fim"])
        if a is not None and b is not None and p["w"].strip():
            ws.append((a, max(b, a + 0.08), p["w"].strip()))
    out, cur = [], []
    for a, b, w in ws:
        cheio = len(cur) >= max_pal or len(" ".join(x[2] for x in cur + [(a, b, w)])) > max_chars
        if cheio and cur and cur[-1][2].lower() in LIGA and len(cur) < max_pal + 2:
            cheio = False                                   # não termina a legenda em "e / de / que": leva a palavra seguinte junto
        if cur and (cheio or a - cur[-1][1] > pausa):
            out.append(cur); cur = []
        cur.append((a, b, w))
        if re.search(r"[.!?…,:;]$", w):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    leg = []
    for k, g in enumerate(out):
        fim = g[-1][1]
        if k + 1 < len(out):
            fim = min(max(fim, out[k + 1][0][0] - 0.05), out[k + 1][0][0])     # cola na próxima quando a folga é pequena
        leg.append({"ini": round(g[0][0], 3), "fim": round(max(fim, g[0][0] + 0.3), 3), "texto": re.sub(r"[,;:]$", "", " ".join(x[2] for x in g))})
    return leg


def grava_srt(legendas, caminho):
    with open(caminho, "w", encoding="utf-8") as f:
        for i, L in enumerate(legendas, 1):
            f.write(f"{i}\n{tc(L['ini'])} --> {tc(L['fim'])}\n{L['texto']}\n\n")
    return caminho
