import wave
from pathlib import Path
import numpy as np

SR = 22050
OUT = Path(__file__).parent / "suara"


def nada(freq, dur, vol=0.5, attack=0.01, release=0.08):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    y = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(2 * np.pi * 2 * freq * t)
    env = np.ones_like(t)
    a, r = int(SR * attack), int(SR * release)
    env[:a] = np.linspace(0, 1, a)
    env[-r:] = np.linspace(1, 0, r)
    return vol * y * env / 1.25


def hening(dur):
    return np.zeros(int(SR * dur))


def sirine(dur, f1=650, f2=950, siklus=1.5, vol=0.6):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    f = f1 + (f2 - f1) * (0.5 - 0.5 * np.cos(2 * np.pi * siklus * t / dur))
    fase = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(fase) + 0.3 * np.sin(2 * fase)
    env = np.ones_like(t)
    r = int(SR * 0.1)
    env[:r] = np.linspace(0, 1, r)
    env[-r:] = np.linspace(1, 0, r)
    return vol * y * env / 1.3


def simpan(nama, data):
    data = np.clip(data, -1, 1)
    pcm = (data * 32767).astype(np.int16)
    with wave.open(str(OUT / nama), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"dibuat: suara/{nama}  ({len(pcm) / SR:.1f} detik)")


def main():
    OUT.mkdir(exist_ok=True)

    simpan("prima.wav", np.concatenate([
        nada(523.25, 0.22, 0.35), nada(659.25, 0.22, 0.35),
        nada(783.99, 0.5, 0.35, release=0.3)]))

    simpan("mulai_lelah.wav", np.concatenate([
        nada(740, 0.28, 0.5), hening(0.05), nada(587, 0.5, 0.5, release=0.25)]))

    bip = np.concatenate([nada(880, 0.16, 0.6, release=0.03), hening(0.1)] * 3)
    simpan("rawan.wav", np.concatenate([bip, hening(0.25), bip]))

    simpan("berhenti_dulu.wav", np.concatenate([
        sirine(1.5, 650, 1000, vol=0.7), sirine(1.5, 650, 1000, vol=0.7)]))


if __name__ == "__main__":
    main()