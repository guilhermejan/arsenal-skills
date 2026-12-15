"""Monta o PROJETO ABERTO para o editor: uma sequência vertical (1080×1920) com os cortes sobre o vídeo ORIGINAL + a legenda (.srt).
O editor abre, vê cada corte na linha do tempo e pode esticar, desfazer ou mover qualquer um.

Gera <nome>.xml (formato "Final Cut Pro 7 XML": no Premiere, Arquivo › Importar; o DaVinci Resolve também abre) e <nome>.srt.

Uso:
  python3 projeto_premiere.py --cortes pasta/cortes.json --saida pasta --nome "Vídeo 1"
     (cortes.json vem da skill corte-de-pausas; ele já guarda o caminho do vídeo bruto. Para trocar: --video outro.mp4)
O XML aponta para o vídeo pelo caminho deste computador. Em outro computador, na 1ª abertura o editor pede para localizar a mídia.
"""
import argparse, json, os, subprocess, sys, urllib.parse
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frases import frases, grava_srt

W, H = 1080, 1920


def info(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", src], capture_output=True, text=True)
    d = json.loads(r.stdout or "{}")
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), None)
    if not v:
        sys.exit(f"Não consegui ler o vídeo {src}. O ffmpeg está instalado e o arquivo existe?")
    au = next((s for s in d.get("streams", []) if s.get("codec_type") == "audio"), None)
    num, den = (v.get("avg_frame_rate") or v.get("r_frame_rate") or "30/1").split("/")
    fps = float(num) / float(den or 1) if float(den or 1) else 30.0
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd:
            rot = int(float(sd["rotation"]))
    rot = rot or int(float((v.get("tags") or {}).get("rotate", 0)))
    w, h = int(v.get("width") or W), int(v.get("height") or H)
    if abs(rot) % 180 == 90:
        w, h = h, w
    return {"fps": fps, "w": w, "h": h, "dur": float(d.get("format", {}).get("duration") or 0), "canais": int(au.get("channels", 2)) if au else 0}


def exporta(src, manter, legendas, saida, nome):
    os.makedirs(saida, exist_ok=True)
    inf = info(src); fps = inf["fps"]; base = round(fps); ntsc = abs(fps - base) > 0.01
    rate = f"<rate><timebase>{base}</timebase><ntsc>{'TRUE' if ntsc else 'FALSE'}</ntsc></rate>"
    fr = lambda s: int(round(s * fps))
    trechos = []
    for a, b in manter:                                        # trechos colados no bruto viram um só (senão é corte à toa na linha do tempo)
        if trechos and fr(a) - fr(trechos[-1][1]) <= 1:
            trechos[-1][1] = max(trechos[-1][1], b)
        else:
            trechos.append([a, b])
    url = "file://localhost" + urllib.parse.quote(os.path.abspath(src).replace("\\", "/"))
    arq = os.path.basename(src); dur_src = fr(inf["dur"]); vclips, aclips, pos = [], [], 0
    esc = max(W / inf["w"], H / inf["h"]) * 100                # vídeo deitado entra ampliado para preencher o 9:16
    filtro = "" if abs(esc - 100) < 0.5 else (
        '<filter><effect><name>Basic Motion</name><effectid>basic</effectid><effectcategory>motion</effectcategory><effecttype>motion</effecttype>'
        '<mediatype>video</mediatype><parameter authoringApp="PremierePro"><parameterid>scale</parameterid><name>Scale</name><valuemin>0</valuemin>'
        f'<valuemax>1000</valuemax><value>{esc:.2f}</value></parameter></effect></filter>')
    for k, (a, b) in enumerate(trechos, 1):
        ini, fim = fr(a), fr(b)
        if fim <= ini:
            continue
        n = fim - ini
        fdef = (f'<file id="file-1"><name>{escape(arq)}</name><pathurl>{url}</pathurl>{rate}<duration>{dur_src}</duration><media><video><samplecharacteristics>{rate}'
                f"<width>{inf['w']}</width><height>{inf['h']}</height></samplecharacteristics></video>"
                + (f"<audio><samplecharacteristics><depth>16</depth><samplerate>48000</samplerate></samplecharacteristics><channelcount>{inf['canais']}</channelcount></audio>" if inf["canais"] else "")
                + "</media></file>") if not vclips else '<file id="file-1"/>'
        lk = (f'<link><linkclipref>v{k}</linkclipref><mediatype>video</mediatype><trackindex>1</trackindex><clipindex>{k}</clipindex></link>'
              + (f'<link><linkclipref>a{k}</linkclipref><mediatype>audio</mediatype><trackindex>1</trackindex><clipindex>{k}</clipindex><groupindex>1</groupindex></link>' if inf["canais"] else ""))
        comum = f"<name>{escape(arq)}</name><enabled>TRUE</enabled><duration>{dur_src}</duration>{rate}<start>{pos}</start><end>{pos + n}</end><in>{ini}</in><out>{fim}</out>"
        vclips.append(f'<clipitem id="v{k}">{comum}{fdef}{filtro}{lk}</clipitem>')
        if inf["canais"]:
            aclips.append(f'<clipitem id="a{k}">{comum}<file id="file-1"/><sourcetrack><mediatype>audio</mediatype><trackindex>1</trackindex></sourcetrack>{lk}</clipitem>')
        pos += n
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n<xmeml version="4"><sequence id="seq-1">'
           f"<name>{escape(nome)}</name><duration>{pos}</duration>{rate}<media><video><format><samplecharacteristics>{rate}"
           f"<width>{W}</width><height>{H}</height><pixelaspectratio>square</pixelaspectratio><fielddominance>none</fielddominance>"
           f"</samplecharacteristics></format><track>{''.join(vclips)}</track></video>"
           "<audio><format><samplecharacteristics><depth>16</depth><samplerate>48000</samplerate></samplecharacteristics></format>"
           f"<track>{''.join(aclips)}</track></audio></media></sequence></xmeml>\n")
    px = os.path.join(saida, f"{nome}.xml"); open(px, "w", encoding="utf-8").write(xml)
    ps = grava_srt(legendas, os.path.join(saida, f"{nome}.srt"))
    return px, ps, len(vclips), pos / fps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cortes", required=True); ap.add_argument("--saida", required=True); ap.add_argument("--nome", default="Projeto"); ap.add_argument("--video")
    ap.add_argument("--palavras", type=int, default=4); ap.add_argument("--letras", type=int, default=22)
    a = ap.parse_args()
    d = json.load(open(a.cortes, encoding="utf-8")); src = a.video or d.get("video")
    if not src or not os.path.exists(src):
        sys.exit("Não achei o vídeo bruto. Passe o caminho com --video.")
    fora = set(d.get("fora", [])); pal = [p for i, p in enumerate(d["palavras"]) if i not in fora]
    leg = frases(pal, d["manter"], a.palavras, a.letras)
    px, ps, n, dur = exporta(src, d["manter"], leg, a.saida, a.nome)
    print(f"sequência 1080×1920 com {n} trechos, {dur:.1f} s, {len(leg)} legendas\nprojeto: {px}\nlegenda: {ps}\n"
          "No Premiere: Arquivo › Importar o .xml (abre a sequência) e arraste o .srt para a sequência (vira faixa de legenda).")


if __name__ == "__main__":
    main()
