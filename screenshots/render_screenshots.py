"""
Mengubah output-demo.txt menjadi gambar bertema terminal gelap,
sebagai "screenshot hasil program" untuk laporan praktikum.
Jalankan: python screenshots/render_screenshots.py
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
OUT = BASE / "output-demo.txt"

FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_MONO_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

BG = (15, 17, 23)
CARD = (30, 33, 40)
TEXT = (215, 215, 215)
TEAL = (78, 201, 176)
GREEN = (126, 231, 135)
YELLOW = (229, 192, 123)
GRAY = (120, 126, 134)
TITLEBAR = (48, 52, 62)

LINE_H = 22
PAD = 26
BAR_H = 34


def warna_teks(baris: str):
    if baris.startswith("="):
        return GRAY
    if baris.startswith(">>"):
        return TEAL
    if "[OK]" in baris:
        return GREEN
    if "!" in baris:
        return YELLOW
    if baris.strip().startswith("-") and ("Buku" in baris or "P00" in baris):
        return TEXT
    return TEXT


import re

def bersihkan_menu(baris):
    """Membuang blok MENU UTAMA yang berulang agar screenshot ringkas."""
    def dihapus(b: str) -> bool:
        s = b.strip()
        if s == "-" * 40:
            return True
        if s == "MENU UTAMA":
            return True
        if s.startswith("Pilih menu"):
            return True
        if re.match(r"^[0-7]\.\s", s):
            return True
        return False

    hasil = [b for b in baris if not dihapus(b)]
    # hilangkan baris kosong berlebih
    rapi, prev_kosong = [], False
    for b in hasil:
        kosong = b.strip() == ""
        if kosong and prev_kosong:
            continue
        rapi.append(b)
        prev_kosong = kosong
    return rapi


def gambar(nama_file, judul, baris):
    font = ImageFont.truetype(FONT_MONO, 15)
    font_bold = ImageFont.truetype(FONT_MONO_BOLD, 15)
    max_len = max((len(b) for b in baris), default=40)
    char_w = font.getlength("m")
    width = int(char_w * max_len) + PAD * 2
    height = BAR_H + PAD * 2 + LINE_H * len(baris)

    img = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, width, BAR_H], fill=TITLEBAR)
    for i, c in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        d.ellipse([14 + i * 18, 11, 24 + i * 18, 21], fill=c)
    d.text((width // 2 - 90, 10), "python main.py  —  " + judul,
           font=font, fill=GRAY)

    y = BAR_H + PAD
    for b in baris:
        d.text((PAD, y), b, font=font_bold if b.startswith("=") else font,
               fill=warna_teks(b))
        y += LINE_H

    img.save(BASE / nama_file)
    print(f"Tersimpan: {nama_file} ({width}x{height})")


def main():
    baris = OUT.read_text(encoding="utf-8").splitlines()

    # 1) Screenshot menu utama + data awal
    akhir_menu = next(i for i, b in enumerate(baris) if b.startswith(">>"))
    gambar("01-menu-utama.png", "menu utama", baris[:akhir_menu])

    bersih = bersihkan_menu(baris)
    idx_pinjam = next(i for i, b in enumerate(bersih)
                      if b.startswith(">> PINJAM BUKU"))

    # 2) Daftar buku & anggota (polimorfisme info())
    gambar("02-daftar-buku-dan-anggota.png", "daftar data",
           bersih[:idx_pinjam])

    # 3) Transaksi pinjam - kembalikan (denda polimorfik)
    gambar("03-transaksi-pinjam-kembalikan.png", "transaksi peminjaman",
           bersih[idx_pinjam:])


if __name__ == "__main__":
    main()
