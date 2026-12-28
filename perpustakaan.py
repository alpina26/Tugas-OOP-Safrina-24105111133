"""
Modul Perpustakaan (kelas Manager)
Mendemonstrasikan Encapsulation: seluruh koleksi data disimpan sebagai
atribut privat (diawali dua garis bawah: __buku, __anggota, __riwayat)
dan hanya boleh diakses lewat method yang disediakan.
"""

from models import (
    BukuFiksi, BukuNonFiksi,
    AnggotaMahasiswa, AnggotaUmum,
    Peminjaman,
)


class Perpustakaan:
    def __init__(self, nama: str = "Perpustakaan Kampus"):
        self.__nama = nama
        self.__buku = {}          # kode -> objek Buku
        self.__anggota = {}       # nomor -> objek Anggota
        self.__riwayat = []       # daftar objek Peminjaman
        self.__no_pinjam = 1

    # ---------- Enkapsulasi: properti baca-saja ----------
    @property
    def nama(self) -> str:
        return self.__nama

    # ---------- CRUD Buku ----------
    def tambah_buku(self, buku):
        if buku.kode in self.__buku:
            raise ValueError(f"Buku dengan kode {buku.kode} sudah ada.")
        self.__buku[buku.kode] = buku
        return buku

    def cari_buku(self, kode: str):
        return self.__buku.get(kode.strip().upper())

    def daftar_buku(self):
        return list(self.__buku.values())

    # ---------- CRUD Anggota ----------
    def tambah_anggota(self, anggota):
        if anggota.nomor in self.__anggota:
            raise ValueError(f"Anggota {anggota.nomor} sudah terdaftar.")
        self.__anggota[anggota.nomor] = anggota
        return anggota

    def cari_anggota(self, nomor: str):
        return self.__anggota.get(nomor.strip().upper())

    def daftar_anggota(self):
        return list(self.__anggota.values())

    # ---------- Transaksi ----------
    def pinjam_buku(self, nomor_anggota: str, kode_buku: str,
                    lama_hari: int = 7) -> Peminjaman:
        anggota = self.cari_anggota(nomor_anggota)
        if anggota is None:
            raise ValueError("Nomor anggota tidak ditemukan.")
        buku = self.cari_buku(kode_buku)
        if buku is None:
            raise ValueError("Kode buku tidak ditemukan.")
        if buku.stok <= 0:
            raise ValueError(f"Stok buku '{buku.judul}' sedang kosong.")

        anggota.pinjam()          # validasi batas pinjam + naikkan hitungan
        buku.kurangi_stok(1)

        id_pinjam = f"P{self.__no_pinjam:03d}"
        self.__no_pinjam += 1
        transaksi = Peminjaman(id_pinjam, buku, anggota, lama_hari)
        self.__riwayat.append(transaksi)
        return transaksi

    def kembalikan_buku(self, id_pinjam: str, hari_telat: int):
        transaksi = next(
            (p for p in self.__riwayat
             if p.id_pinjam == id_pinjam.strip().upper() and not p.dikembalikan),
            None,
        )
        if transaksi is None:
            raise ValueError("Data peminjaman aktif tidak ditemukan.")
        denda = transaksi.kembalikan(hari_telat)
        return transaksi, denda

    def daftar_peminjaman_aktif(self):
        return [p for p in self.__riwayat if not p.dikembalikan]

    def semua_peminjaman(self):
        return list(self.__riwayat)

    # ---------- Seed data awal ----------
    def data_awal(self):
        self.tambah_buku(BukuFiksi(
            "B001", "Laskar Pelangi", "Andrea Hirata", "Drama", 3))
        self.tambah_buku(BukuFiksi(
            "B002", "Bumi Manusia", "Pramoedya Ananta Toer", "Sejarah", 2))
        self.tambah_buku(BukuNonFiksi(
            "B003", "Pemrograman Python untuk Pemula", "Safrina",
            "Pemrograman", 4))
        self.tambah_buku(BukuNonFiksi(
            "B004", "Fisika Dasar Jilid 1", "Resnick & Halliday",
            "Fisika", 2))

        self.tambah_anggota(AnggotaMahasiswa(
            "A001", "Safrina", "24105111133", "Informatika"))
        self.tambah_anggota(AnggotaUmum(
            "A002", "Siti Aminah", "Guru SMA"))
