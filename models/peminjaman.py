"""
Modul Peminjaman
Mencatat satu transaksi peminjaman buku oleh anggota.
"""

from datetime import date, timedelta
from .buku import Buku
from .anggota import Anggota


class Peminjaman:
    """Object transaksi: buku tertentu dipinjam anggota tertentu."""

    def __init__(self, id_pinjam: str, buku: Buku, anggota: Anggota,
                 lama_hari: int = 7):
        self._id_pinjam = id_pinjam
        self._buku = buku
        self._anggota = anggota
        self._tanggal_pinjam = date.today()
        self._jatuh_tempo = self._tanggal_pinjam + timedelta(days=lama_hari)
        self._dikembalikan = False
        self._hari_telat = 0
        self._denda = 0

    @property
    def id_pinjam(self) -> str:
        return self._id_pinjam

    @property
    def buku(self) -> Buku:
        return self._buku

    @property
    def anggota(self) -> Anggota:
        return self._anggota

    @property
    def dikembalikan(self) -> bool:
        return self._dikembalikan

    @property
    def denda(self) -> int:
        return self._denda

    def kembalikan(self, hari_telat: int) -> int:
        """Proses pengembalian; menghitung denda secara polimorfik
        lewat method hitung_denda milik masing-masing Anggota."""
        self._dikembalikan = True
        self._hari_telat = max(0, hari_telat)
        self._denda = self._anggota.hitung_denda(self._hari_telat)
        self._buku.tambah_stok(1)   # stok dikembalikan saat buku pulang
        self._anggota.kembalikan()
        return self._denda

    def info(self) -> str:
        status = "DIKEMBALIKAN" if self._dikembalikan else "MASIH DIPINJAM"
        teks = (f"{self._id_pinjam} | Buku: {self._buku.judul} | "
                f"Anggota: {self._anggota.nama} | "
                f"Pinjam: {self._tanggal_pinjam.isoformat()} | "
                f"Tempo: {self._jatuh_tempo.isoformat()} | {status}")
        if self._dikembalikan:
            teks += (f" | Telat: {self._hari_telat} hari | "
                     f"Denda: Rp{self._denda:,}".replace(",", "."))
        return teks
