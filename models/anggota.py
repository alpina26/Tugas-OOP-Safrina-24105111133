"""
Modul Anggota
Mendemonstrasikan:
- Inheritance: AnggotaMahasiswa dan AnggotaUmum mewarisi Anggota
- Polymorphism: hitung_denda() dan info() di-override, tarif denda berbeda
- Encapsulation: atribut _nomor, _nama, _denda_per_hari dilindungi
"""


class Anggota:
    """Kelas induk anggota perpustakaan."""

    def __init__(self, nomor: str, nama: str, maks_pinjam: int = 2,
                 denda_per_hari: int = 2000):
        self._nomor = nomor.strip().upper()
        self._nama = nama.strip()
        self._maks_pinjam = maks_pinjam
        self._denda_per_hari = denda_per_hari
        self._jumlah_dipinjam = 0  # buku yang sedang dipinjam

    @property
    def nomor(self) -> str:
        return self._nomor

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def maks_pinjam(self) -> int:
        return self._maks_pinjam

    @property
    def jumlah_dipinjam(self) -> int:
        return self._jumlah_dipinjam

    @property
    def denda_per_hari(self) -> int:
        return self._denda_per_hari

    def pinjam(self):
        if self._jumlah_dipinjam >= self._maks_pinjam:
            raise ValueError(
                f"{self._nama} sudah mencapai batas pinjam "
                f"{self._maks_pinjam} buku.")
        self._jumlah_dipinjam += 1

    def kembalikan(self):
        if self._jumlah_dipinjam > 0:
            self._jumlah_dipinjam -= 1

    def hitung_denda(self, hari_telat: int) -> int:
        """Polimorfisme: tiap subclass bisa menarifkan denda berbeda."""
        if hari_telat <= 0:
            return 0
        return hari_telat * self._denda_per_hari

    def tipe(self) -> str:
        return "Umum"

    def info(self) -> str:
        return (f"{self._nomor} | {self._nama} | Tipe: {self.tipe()} | "
                f"Meminjam: {self._jumlah_dipinjam}/{self._maks_pinjam} | "
                f"Denda Rp{self._denda_per_hari:,}/hari").replace(",", ".")


class AnggotaMahasiswa(Anggota):
    """Subclass mahasiswa: boleh pinjam 3 buku, denda lebih ringan."""

    def __init__(self, nomor: str, nama: str, nim: str, jurusan: str):
        super().__init__(nomor, nama, maks_pinjam=3, denda_per_hari=500)
        self._nim = nim.strip()
        self._jurusan = jurusan.strip()

    @property
    def nim(self) -> str:
        return self._nim

    @property
    def jurusan(self) -> str:
        return self._jurusan

    def tipe(self) -> str:
        return "Mahasiswa"

    def info(self) -> str:
        return (f"{self._nomor} | {self._nama} | Mahasiswa | NIM: {self._nim} | "
                f"Jurusan: {self._jurusan} | "
                f"Meminjam: {self._jumlah_dipinjam}/{self._maks_pinjam} | "
                f"Denda Rp{self._denda_per_hari:,}/hari").replace(",", ".")


class AnggotaUmum(Anggota):
    """Subclass masyarakat umum: pinjam 1 buku, denda lebih tinggi."""

    def __init__(self, nomor: str, nama: str, pekerjaan: str):
        super().__init__(nomor, nama, maks_pinjam=1, denda_per_hari=2000)
        self._pekerjaan = pekerjaan.strip()

    @property
    def pekerjaan(self) -> str:
        return self._pekerjaan

    def tipe(self) -> str:
        return "Umum"

    def info(self) -> str:
        return (f"{self._nomor} | {self._nama} | Umum | Pekerjaan: "
                f"{self._pekerjaan} | Meminjam: {self._jumlah_dipinjam}/"
                f"{self._maks_pinjam} | "
                f"Denda Rp{self._denda_per_hari:,}/hari").replace(",", ".")
