"""
Sistem Informasi Perpustakaan - Tugas Praktikum OOP
=====================================================
Nama  : Safrina
NIM   : 24105111133
Tema  : Sistem Perpustakaan
Bahasa: Python

Jalankan:  python main.py
Konsep OOP yang diterapkan:
  1. Class dan Object        (models/buku.py, anggota.py, peminjaman.py)
  2. Attribute dan Method   (setiap class punya atribut & method)
  3. Encapsulation          (atribut privat _xxx / __xxx + property)
  4. Inheritance            (BukuFiksi/NonFiksi, AnggotaMahasiswa/Umum)
  5. Polymorphism           (info(), jenis(), hitung_denda() di-override)
"""

import sys

from perpustakaan import Perpustakaan
from models import BukuFiksi, BukuNonFiksi, AnggotaMahasiswa, AnggotaUmum

GARIS = "=" * 64


def tanya(label: str, default=None, wajib: bool = True):
    """Membaca input dari pengguna; aman terhadap EOF (mode demo/pipa)."""
    try:
        nilai = input(label).strip()
    except EOFError:
        return default if default is not None else ""
    if nilai == "" and default is not None:
        return default
    if nilai == "" and wajib and sys.stdin.isatty():
        print("  ! Input tidak boleh kosong.")
        return tanya(label, default, wajib)
    return nilai


def tanya_int(label: str, default: int = 0) -> int:
    """Membaca input bilangan bulat; aman jika isinya bukan angka."""
    raw = tanya(label, default=str(default))
    try:
        return int(raw)
    except ValueError:
        print(f"  ! '{raw}' bukan angka valid, memakai nilai {default}.")
        return default


def tampilkan_judul():
    print(GARIS)
    print(" SISTEM INFORMASI PERPUSTAKAAN - TUGAS PRAKTIKUM OOP".center(64))
    print(" Nama: Safrina | NIM: 24105111133 | Bahasa: Python".center(64))
    print(GARIS)


def menu():
    print("\n" + "-" * 40)
    print(" MENU UTAMA")
    print("-" * 40)
    print(" 1. Daftar Buku")
    print(" 2. Daftar Anggota")
    print(" 3. Tambah Buku")
    print(" 4. Tambah Anggota")
    print(" 5. Pinjam Buku")
    print(" 6. Kembalikan Buku")
    print(" 7. Daftar Peminjaman Aktif")
    print(" 0. Keluar")
    print("-" * 40)


def main():
    perpus = Perpustakaan("Perpustakaan Kampus")
    perpus.data_awal()

    tampilkan_judul()
    print(f" Selamat datang di {perpus.nama}!")

    while True:
        menu()
        pilih = tanya(" Pilih menu [0-7]: ")

        try:
            if pilih == "1":
                print("\n>> DAFTAR BUKU")
                data = perpus.daftar_buku()
                if not data:
                    print(" (Belum ada buku.)")
                for b in data:
                    # Polimorfisme: info() dan jenis() berbeda tiap subclass
                    print(f"  - [{b.jenis()}] {b.info()}")

            elif pilih == "2":
                print("\n>> DAFTAR ANGGOTA")
                data = perpus.daftar_anggota()
                if not data:
                    print(" (Belum ada anggota.)")
                for a in data:
                    print(f"  - {a.info()}")

            elif pilih == "3":
                print("\n>> TAMBAH BUKU")
                jenis = tanya(" Jenis buku? 1) Fiksi  2) Non-Fiksi: ",
                              default="1")
                kode = tanya(" Kode buku (mis. B005): ")
                judul = tanya(" Judul buku: ")
                penulis = tanya(" Nama penulis: ")
                if jenis == "1":
                    genre = tanya(" Genre (mis. Drama): ")
                    stok = tanya_int(" Stok awal: ", 0)
                    perpus.tambah_buku(
                        BukuFiksi(kode, judul, penulis, genre, stok))
                else:
                    subjek = tanya(" Subjek (mis. Matematika): ")
                    stok = tanya_int(" Stok awal: ", 0)
                    perpus.tambah_buku(
                        BukuNonFiksi(kode, judul, penulis, subjek, stok))
                print("  [OK] Buku berhasil ditambahkan.")

            elif pilih == "4":
                print("\n>> TAMBAH ANGGOTA")
                jenis = tanya(" Jenis anggota? 1) Mahasiswa  2) Umum: ",
                              default="1")
                nomor = tanya(" Nomor anggota (mis. A003): ")
                nama = tanya(" Nama anggota: ")
                if jenis == "1":
                    nim = tanya(" NIM: ")
                    jurusan = tanya(" Jurusan: ")
                    perpus.tambah_anggota(
                        AnggotaMahasiswa(nomor, nama, nim, jurusan))
                else:
                    pekerjaan = tanya(" Pekerjaan: ")
                    perpus.tambah_anggota(
                        AnggotaUmum(nomor, nama, pekerjaan))
                print("  [OK] Anggota berhasil didaftarkan.")

            elif pilih == "5":
                print("\n>> PINJAM BUKU")
                nomor = tanya(" Nomor anggota: ")
                kode = tanya(" Kode buku: ")
                lama = tanya_int(" Lama pinjam (hari, default 7): ", 7)
                trx = perpus.pinjam_buku(nomor, kode, lama)
                print(f"  [OK] Peminjaman {trx.id_pinjam} tercatat.")
                print(f"       {trx.info()}")

            elif pilih == "6":
                print("\n>> KEMBALIKAN BUKU")
                id_trx = tanya(" ID peminjaman (mis. P001): ")
                hari = tanya_int(" Telat berapa hari?: ", 0)
                trx, denda = perpus.kembalikan_buku(id_trx, hari)
                print(f"  [OK] Buku dikembalikan. {trx.info()}")
                if denda > 0:
                    print(f"       Denda yang harus dibayar: Rp{denda:,}"
                          .replace(",", "."))

            elif pilih == "7":
                print("\n>> DAFTAR PEMINJAMAN AKTIF")
                data = perpus.daftar_peminjaman_aktif()
                if not data:
                    print(" (Tidak ada buku yang sedang dipinjam.)")
                for p in data:
                    print(f"  - {p.info()}")

            elif pilih == "0":
                print("\n Terima kasih telah menggunakan sistem perpustakaan!")
                break

            else:
                print("  ! Pilihan tidak valid, silakan ulangi.")

        except ValueError as e:
            print(f"  ! Gagal: {e}")


if __name__ == "__main__":
    main()
