"""Transcrição com o tempo de cada palavra + utilidades de áudio. Só precisa de ffmpeg e de UM destes dois:
  - faster-whisper   →  pip install faster-whisper            (Windows, Mac e Linux; baixa o modelo sozinho na 1ª vez)
  - whisper.cpp      →  comando `whisper-cli` + um modelo .bin apontado em WHISPER_CPP_MODELO  (Mac: brew install whisper-cpp)

Uso direto:  python3 transcreve.py video.mp4 --saida pasta      → pasta/palavras.json  [{"w", "ini", "fim"}, ...]
Modelo do faster-whisper: variável WHISPER_MODELO (padrão "small"; "medium" erra menos e demora mais).
"""
import argparse, glob, hashlib, json, os, re, shutil, subprocess, sys, unicodedata


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def duracao(p):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout or 0)


def silencios(wavp, ruido="-35dB", minimo=0.15):
    r = sh(["ffmpeg", "-i", wavp, "-af", f"silencedetect=noise={ruido}:d={minimo}", "-f", "null", "-"])
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    if len(ini) > len(fim):
        fim.append(duracao(wavp))
    return list(zip(ini, fim))


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in w if unicodedata.category(c) != "Mn"))


def extrai_wav(video, wavp):
    r = sh(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "16000", wavp])
    if not os.path.exists(wavp):
        sys.exit("Não consegui ler o áudio do vídeo. O ffmpeg está instalado? " + r.stderr[-300:])


def _modelo_cpp():
    m = os.environ.get("WHISPER_CPP_MODELO")
    if m and os.path.exists(m):
        return m
    for pasta in ("~/.cache/whisper.cpp", "~/whisper.cpp/models", "/opt/homebrew/share/whisper-cpp", "/usr/local/share/whisper-cpp", "."):
        achados = sorted(glob.glob(os.path.join(os.path.expanduser(pasta), "ggml-*.bin")), key=os.path.getsize, reverse=True)
        if achados:
            return achados[0]
    return None


def _motor(idioma):
    """Devolve uma função(wav) → [(palavra, ini, fim)] com os tempos relativos ao começo do wav."""
    try:
        from faster_whisper import WhisperModel
        modelo = WhisperModel(os.environ.get("WHISPER_MODELO", "small"), device="auto", compute_type="int8")

        def fw(wav):
            import wave, numpy as np                            # lê o wav direto (16 kHz mono): não depende do decodificador de áudio do faster-whisper
            with wave.open(wav) as w:
                audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
            segs, _ = modelo.transcribe(audio, language=idioma, word_timestamps=True, condition_on_previous_text=False, beam_size=5)
            return [(w.word.strip(), float(w.start), float(w.end)) for s in segs for w in (s.words or []) if w.word.strip()]
        return fw, "faster-whisper"
    except ImportError:
        pass
    cli, modelo = shutil.which("whisper-cli") or shutil.which("whisper-cpp"), _modelo_cpp()
    if cli and modelo:
        def cpp(wav):
            base = os.path.splitext(wav)[0]
            sh([cli, "-m", modelo, "-f", wav, "-l", idioma, "-ojf", "-of", base, "-np", "-mc", "0"])
            out = []
            if os.path.exists(base + ".json"):
                for seg in json.load(open(base + ".json", encoding="utf-8", errors="replace")).get("transcription", []):
                    for tk in seg.get("tokens", []):
                        tx = tk.get("text", "")
                        if tx.startswith("[_") or not tx.strip():
                            continue
                        i0, i1 = tk["offsets"]["from"] / 1000, tk["offsets"]["to"] / 1000
                        if tx.startswith(" ") or not out:
                            out.append([tx.strip(), i0, i1])
                        else:                                   # pedaço de palavra: cola na anterior
                            out[-1][0] += tx; out[-1][2] = i1
                os.remove(base + ".json")
            return [tuple(x) for x in out]
        return cpp, "whisper.cpp"
    sys.exit("Falta o transcritor. Instale UM dos dois e rode de novo:\n"
             "  pip install faster-whisper\n"
             "  ou whisper.cpp (Mac: brew install whisper-cpp) + um modelo .bin apontado na variável WHISPER_CPP_MODELO")


def palavras(video, pasta, idioma="pt", alvo=8.0):
    """Transcreve em pedaços curtos (~8 s) cortados no silêncio. Pedaço longo faz o modelo "limpar" as repetições,
    e é justamente a frase repetida que o corte precisa enxergar. Guarda o resultado em pasta/palavras.json."""
    os.makedirs(pasta, exist_ok=True)
    st = os.stat(video); chave = hashlib.md5(f"{os.path.abspath(video)}|{st.st_size}|{int(st.st_mtime)}|{idioma}".encode()).hexdigest()
    cache = os.path.join(pasta, "palavras.json")
    if os.path.exists(cache):
        d = json.load(open(cache, encoding="utf-8"))
        if d.get("chave") == chave:
            return d["palavras"]
    wavp = os.path.join(pasta, "_audio.wav"); extrai_wav(video, wavp)
    dur = duracao(wavp); meios = [(a + b) / 2 for a, b in silencios(wavp, minimo=0.25)]
    lim, t = [0.0], 0.0
    while dur - t > alvo * 1.5:
        c = [x for x in meios if t + alvo * 0.6 <= x <= t + alvo * 1.5]
        t = min(c, key=lambda x: abs(x - (t + alvo))) if c else t + alvo
        lim.append(t)
    lim.append(dur)
    motor, nome = _motor(idioma)
    pal = []
    for n, (a, b) in enumerate(zip(lim, lim[1:])):
        pd = os.path.join(pasta, f"_p{n}.wav")
        sh(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", wavp, pd])
        for w, i0, i1 in motor(pd):
            pal.append({"w": w, "ini": round(a + i0, 3), "fim": round(a + max(i1, i0 + 0.02), 3)})
        os.remove(pd)
    sil = silencios(wavp)
    for p in pal:                                              # o transcritor cola o fim da palavra na próxima: o silêncio dá o fim real
        for a, b in sil:
            if p["ini"] < a < p["fim"]:
                p["fim"] = round(a, 3); break
    os.remove(wavp)
    json.dump({"chave": chave, "motor": nome, "palavras": pal}, open(cache, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return pal


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--saida", default="."); ap.add_argument("--idioma", default="pt")
    a = ap.parse_args(); p = palavras(a.video, a.saida, a.idioma)
    print(f"{len(p)} palavras → {os.path.join(a.saida, 'palavras.json')}"); print(" ".join(x["w"] for x in p)[:1200])
