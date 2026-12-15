"""Vira um vídeo deitado (16:9) em vertical (9:16, 1080×1920) mantendo o rosto no centro do quadro.

Uso:
  python3 vertical.py --video deitado.mp4 --saida pasta               → tenta achar o rosto sozinho (se houver OpenCV com detector de rosto); senão usa o centro e avisa
  python3 vertical.py --video deitado.mp4 --saida pasta --x 0.62      → você diz onde fica o rosto (0 = borda esquerda, 1 = direita)
  python3 vertical.py --video deitado.mp4 --saida pasta --quadro      → só grava pasta/quadro-guia.jpg com 9 linhas (10 %, 20 % … 90 %)
                                                                        para olhar e escolher o --x
O corte é fixo (não acompanha quem anda pelo quadro). Vídeo que já é vertical só é ajustado para 1080×1920.
"""
import argparse, json, os, statistics, subprocess, sys


def info(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams", "-show_format", "-of", "json", video], capture_output=True, text=True)
    d = json.loads(r.stdout or "{}"); v = (d.get("streams") or [{}])[0]
    if not v:
        sys.exit("Não consegui ler o vídeo. O ffmpeg está instalado?")
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd:
            rot = int(float(sd["rotation"]))
    rot = rot or int(float((v.get("tags") or {}).get("rotate", 0)))
    w, h = int(v["width"]), int(v["height"])
    if abs(rot) % 180 == 90:
        w, h = h, w                                         # tamanho como o vídeo APARECE (celular grava deitado + aviso de rotação)
    return w, h, float(d.get("format", {}).get("duration") or 0)


def rosto_x(video, dur, n=12):
    """Posição horizontal do rosto (0–1), pela mediana de n quadros. None se não houver OpenCV ou rosto."""
    try:
        import cv2
        cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    except Exception:                                       # sem OpenCV, ou versão sem o detector de rosto clássico
        return None, "sem detector de rosto"
    cap = cv2.VideoCapture(video); xs = []
    for k in range(n):
        cap.set(cv2.CAP_PROP_POS_MSEC, dur * (k + 0.5) / n * 1000)
        ok, fr = cap.read()
        if not ok:
            continue
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY); fs = cas.detectMultiScale(g, 1.1, 5, minSize=(g.shape[1] // 14, g.shape[1] // 14))
        if len(fs):
            x, y, fw, fh = max(fs, key=lambda b: b[2] * b[3]); xs.append((x + fw / 2) / g.shape[1])
    cap.release()
    if len(xs) < 3:
        return None, f"rosto achado em só {len(xs)} de {n} quadros"
    return statistics.median(xs), f"rosto em {len(xs)} de {n} quadros, variação {max(xs) - min(xs):.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True); ap.add_argument("--saida", required=True); ap.add_argument("--x", default="auto"); ap.add_argument("--quadro", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True); w, h, dur = info(a.video); nome = os.path.splitext(os.path.basename(a.video))[0]
    if a.quadro:
        guia = os.path.join(a.saida, "quadro-guia.jpg")
        linhas = ",".join(f"drawbox=x=iw*{k}/10-2:y=0:w=4:h=ih:color=lime@0.9:t=fill" for k in range(1, 10))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(dur / 2), "-i", a.video, "-frames:v", "1", "-vf", linhas + ",scale=1280:-2", guia])
        print(f"quadro com as 9 linhas (10 % … 90 % da largura): {guia}. Olhe onde está o rosto e rode de novo com --x 0.NN"); return
    cw = int(h * 9 / 16 / 2) * 2
    if cw >= w:                                              # já é vertical (ou quadrado estreito): só ajusta
        vf, nota = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "o vídeo já era vertical"
    else:
        if a.x == "auto":
            cx, nota = rosto_x(a.video, dur)
            if cx is None:
                cx = 0.5; nota += " → usei o CENTRO. Confira o resultado; se o rosto ficou cortado, rode com --quadro e depois com --x"
        else:
            cx, nota = float(a.x), "posição informada"
        x0 = min(max(int(cx * w - cw / 2), 0), w - cw)
        vf = f"crop={cw}:{h}:{x0}:0,scale=1080:1920"; nota += f" · centro do corte em {cx:.2f} da largura"
    out = os.path.join(a.saida, nome + "-vertical.mp4")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], capture_output=True, text=True)
    if not os.path.exists(out):
        sys.exit("o ffmpeg não gravou o vídeo: " + r.stderr[-400:])
    w2, h2, d2 = info(out); print(f"{w}×{h} → {w2}×{h2}, {d2:.1f} s · {nota}\nvídeo vertical: {out}")


if __name__ == "__main__":
    main()
