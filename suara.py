from pathlib import Path

FOLDER = Path(__file__).parent / "suara"

SUARA = {
    "Prima": "prima.wav",
    "Mulai Lelah": "mulai_lelah.wav",
    "Rawan": "rawan.wav",
    "Berhenti Dulu": "berhenti_dulu.wav",
}


def baca_suara(kategori):
    nama = SUARA.get(kategori)
    if nama is None:
        return None
    path = FOLDER / nama
    return path.read_bytes() if path.exists() else None