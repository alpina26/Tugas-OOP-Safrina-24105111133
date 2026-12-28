# Tugas Praktikum OOP — Sistem Informasi Perpustakaan

| Identitas | Keterangan |
|---|---|
| **Nama** | Safrina |
| **NIM** | 24105111133 |
| **Mata Kuliah** | Praktikum Pemrograman Berorientasi Objek (OOP) |
| **Tema** | 3. Sistem Perpustakaan |
| **Bahasa** | Python 3 (tanpa library tambahan) |
| **Nama Repository** | `Tugas-OOP-Safrina-24105111133` |

Program berbasis menu (terminal) untuk mengelola data **buku**, **anggota**,
dan transaksi **peminjaman / pengembalian** beserta perhitungan denda otomatis.

---

## 1. Konsep OOP yang Diterapkan (Bobot 40%)

| No | Konsep OOP | Implementasi pada program | Lokasi kode |
|----|------------|---------------------------|-------------|
| 1 | **Class dan Object** | Class `Buku`, `Anggota`, `Peminjaman`, `Perpustakaan`. Object dibuat saat program berjalan, mis. buku `B001`, anggota `A001`, transaksi `P001`. | `models/buku.py`, `models/anggota.py`, `models/peminjaman.py`, `perpustakaan.py` |
| 2 | **Attribute dan Method** | Attribute: `_kode`, `_judul`, `_penulis`, `_stok`, `_nama`, `_denda_per_hari`. Method: `info()`, `pinjam()`, `kembalikan()`, `hitung_denda()`, `tambah_stok()`. | seluruh folder `models/` |
| 3 | **Encapsulation** | Attribute dilindungi dengan underscore (`_stok`, `_denda_per_hari`) dan diakses lewat `@property` (getter) serta setter ber-validasi (stok tidak boleh negatif). Koleksi data pada `Perpustakaan` dibuat privat (`__buku`, `__anggota`, `__riwayat`). | `models/buku.py`, `models/anggota.py`, `perpustakaan.py` |
| 4 | **Inheritance** | `BukuFiksi` dan `BukuNonFiksi` mewarisi `Buku`; `AnggotaMahasiswa` dan `AnggotaUmum` mewarisi `Anggota`. Subclass memanggil `super().__init__(...)`. | `models/buku.py`, `models/anggota.py` |
| 5 | **Polymorphism** | Method `info()`, `jenis()`, dan `hitung_denda()` ditimpa (`override`) pada subclass: format informasi buku fiksi/non-fiksi berbeda, dan tarif denda berbeda — Mahasiswa Rp500/hari, Umum Rp2.000/hari. | `models/buku.py`, `models/anggota.py`, `models/peminjaman.py` |

**Contoh bukti polimorfisme denda:** anggota mahasiswa telat 3 hari →
`3 × Rp500 = Rp1.500`; anggota umum dengan hari telat yang sama →
`3 × Rp2.000 = Rp6.000`, karena memanggil `hitung_denda()` milik kelasnya masing-masing.

---

## 2. Fungsionalitas Program (Bobot 30%)

1. **Daftar Buku** — menampilkan seluruh buku beserta jenis, stok, dan pengarang.
2. **Daftar Anggota** — menampilkan anggota mahasiswa maupun umum.
3. **Tambah Buku** — jenis Fiksi (isi *genre*) atau Non-Fiksi (isi *subjek*).
4. **Tambah Anggota** — Mahasiswa (isi NIM & jurusan) atau Umum (isi pekerjaan).
5. **Pinjam Buku** — memvalidasi nomor anggota, kode buku, stok, dan batas jumlah pinjam; stok berkurang otomatis.
6. **Kembalikan Buku** — menghitung denda berdasarkan jumlah hari telat dan tipe anggota.
7. **Daftar Peminjaman Aktif** — menampilkan buku yang belum dikembalikan.
8. **Keluar** — mengakhiri program.

Data awal (seed) dimuat otomatis saat program dijalankan: 4 buku dan 2 anggota.

---

## 3. Struktur Folder (Kerapian Source Code — Bobot 15%)

```
Tugas-OOP-Safrina-24105111133/
├── main.py                  # Menu utama dan alur interaksi pengguna
├── perpustakaan.py          # Class Perpustakaan (manager; data dienkapsulasi)
├── models/
│   ├── __init__.py
│   ├── buku.py              # Buku, BukuFiksi, BukuNonFiksi
│   ├── anggota.py           # Anggota, AnggotaMahasiswa, AnggotaUmum
│   └── peminjaman.py        # Peminjaman
├── screenshots/
│   ├── 01-menu-utama.png
│   ├── 02-daftar-buku-dan-anggota.png
│   ├── 03-transaksi-pinjam-kembalikan.png
│   ├── output-demo.txt      # Rekaman teks lengkap hasil program
│   └── demo-input.txt      # Urutan input untuk demo
└── README.md
```

Pembagian class disimpan per file, penamaan pakai bahasa Inggris yang jelas,
dan setiap modul diberi komentar penjelas konsep OOP-nya.

---

## 4. Cara Menjalankan Program

**Prasyarat:** Python 3.8 atau lebih baru (tidak membutuhkan paket eksternal).

```bash
cd Tugas-OOP-Safrina-24105111133
python main.py        # Linux / macOS
python main.py         # Windows (CMD/PowerShell)
```

Ikuti nomor menu yang muncul, misalnya ketik `1` lalu Enter untuk melihat daftar buku.

---

## 5. Screenshot Hasil Program (Bobot 5%)

### Tampilan menu utama
![Menu Utama](screenshots/01-menu-utama.png)

### Daftar buku dan anggota (polimorfisme `info()`)
![Daftar Buku dan Anggota](screenshots/02-daftar-buku-dan-anggota.png)

### Transaksi pinjam, aktif, dan kembalikan (denda polimorfik)
![Transaksi Peminjaman](screenshots/03-transaksi-pinjam-kembalikan.png)

Rekaman teks lengkap ada di [`screenshots/output-demo.txt`](screenshots/output-demo.txt).

---

## 6. Cara Mengumpulkan ke GitHub (Repository Public)

Format repository sesuai ketentuan: **`Tugas-OOP-Nama-NIM`** →
`Tugas-OOP-Safrina-24105111133`.

1. Buat akun di <https://github.com> (jika belum punya).
2. Klik **New repository**, isi:
   - Repository name: `Tugas-OOP-Safrina-24105111133`
   - Visibility: **Public** (wajib, sesuai catatan tugas)
   - Jangan mencentang "Add a README file".
3. Buka folder project di terminal, lalu jalankan:

```bash
git init
git add .
git commit -m "Tugas Praktikum OOP"
git branch -M main
git remote add origin https://github.com/alpina26/Tugas-OOP-Safrina-24105111133.git
git push -u origin main
```

4. Buka halaman repository, pastikan `README.md`, source code, dan folder `screenshots/` muncul.
5. Salin link repository (https://github.com/alpina26/Tugas-OOP-Safrina-24105111133 )
   dan kumpulkan melalui **Google Classroom**.

---

## 7. Pemetaan Bobot Penilaian

| Aspek | Bobot | Bukti pada pengumpulan |
|---|---:|---|
| Penerapan konsep OOP | 40% | Bagian 1: tabel pemetaan 5 konsep |
| Fungsionalitas program | 30% | Bagian 2 + screenshot transaksi (bagian 5) |
| Kerapian source code | 15% | Bagian 3: struktur folder & komentar modul |
| README dan dokumentasi | 10% | File `README.md` ini |
| Screenshot program | 5% | Folder `screenshots/` |
