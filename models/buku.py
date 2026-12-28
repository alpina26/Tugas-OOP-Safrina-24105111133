"""
Modul Buku
Mendemonstrasikan:
- Class dan Object
- Attribute dan Method
- Encapsulation (atribut privat _stok dengan property + validasi)
- Inheritance (BukuFiksi, BukuNonFiksi mewarisi Buku)
- Polymorphism (method info() dan jenis() di-override tiap subclass)
"""


class Buku:
    """Kelas induk (parent class) untuk semua buku di perpustakaan."""

    def __init__(self, kode: str, judul: str, penulis: str,
                 kategori: str, stok: int = 0):
        # Attribute dilindungi (enkapsulasi): tidak diubah langsung dari luar
        self._kode = kode.strip().upper()
        self._judul = judul.strip()
        self._penulis = penulis.strip()
        self._kategori = kategori.strip()
        self._stok = 0
        self.stok = stok  # lewat setter agar tervalidasi

    # --- Enkapsulasi: getter (property) ---
    @property
    def kode(self) -> str:
        return self._kode

    @property
    def judul(self) -> str:
        return self._judul

    @property
    def penulis(self) -> str:
        return self._penulis

    @property
    def kategori(self) -> str:
        return self._kategori

    @property
    def stok(self) -> int:
        return self._stok

    # --- Enkapsulasi: setter dengan validasi ---
    @stok.setter
    def stok(self, nilai: int):
        if not isinstance(nilai, int):
            raise ValueError("Stok harus berupa bilangan bulat.")
        if nilai < 0:
            raise ValueError("Stok tidak boleh bernilai negatif.")
        self._stok = nilai

    # --- Method ---
    def tambah_stok(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah tambah stok harus lebih dari 0.")
        self.stok = self._stok + jumlah

    def kurangi_stok(self, jumlah: int = 1):
        if self._stok < jumlah:
            raise ValueError(f"Stok '{self._judul}' tidak mencukupi.")
        self.stok = self._stok - jumlah

    def jenis(self) -> str:
        """Polimorfisme: dikembalikan ulang oleh subclass."""
        return "Umum"

    def info(self) -> str:
        """Polimorfisme: dikembalikan ulang oleh subclass."""
        return (f"[{self._kode}] {self._judul} | Penulis: {self._penulis} | "
                f"Kategori: {self._kategori} | Stok: {self._stok}")


class BukuFiksi(Buku):
    """Subclass: buku cerita/fiksi (novel, komik, dongeng)."""

    def __init__(self, kode: str, judul: str, penulis: str,
                 genre: str, stok: int = 0):
        super().__init__(kode, judul, penulis, "Fiksi", stok)
        self._genre = genre.strip()

    @property
    def genre(self) -> str:
        return self._genre

    def jenis(self) -> str:
        return "Fiksi"

    def info(self) -> str:
        return (f"[{self._kode}] {self._judul} | Penulis: {self._penulis} | "
                f"Fiksi - Genre: {self._genre} | Stok: {self._stok}")


class BukuNonFiksi(Buku):
    """Subclass: buku non-fiksi (pelajaran, referensi, ilmiah)."""

    def __init__(self, kode: str, judul: str, penulis: str,
                 subjek: str, stok: int = 0):
        super().__init__(kode, judul, penulis, "Non-Fiksi", stok)
        self._subjek = subjek.strip()

    @property
    def subjek(self) -> str:
        return self._subjek

    def jenis(self) -> str:
        return "Non-Fiksi"

    def info(self) -> str:
        return (f"[{self._kode}] {self._judul} | Penulis: {self._penulis} | "
                f"Non-Fiksi - Subjek: {self._subjek} | Stok: {self._stok}")
