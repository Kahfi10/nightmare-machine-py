import random

# 1. SUPERCLASS (Kelas Induk)
class MesinMimpi:
    """
    Superclass untuk semua jenis mesin pembuat mimpi.
    Menangani fungsionalitas dasar seperti daya dan durasi.
    """
    def __init__(self, id_mesin, durasi_menit):
        self.id_mesin = id_mesin
        self.durasi_menit = durasi_menit
        self._daya_aktif = False # Atribut protected
        print(f"Mesin {self.id_mesin}: Siap. Durasi diatur ke {self.durasi_menit} menit.")

    def mulai(self):
        """Metode dasar untuk memulai mesin."""
        self._daya_aktif = True
        print(f"Mesin {self.id_mesin}: Mulai memproyeksikan mimpi...")

    def tampilkan_laporan(self):
        """Laporan dasar yang akan kita override."""
        print("--- Laporan Mesin ---")
        print(f"ID: {self.id_mesin}")
        print(f"Status Daya: {'Aktif' if self._daya_aktif else 'Nonaktif'}")
        print(f"Durasi: {self.durasi_menit} menit")


# 2. SUBCLASS (Kelas Anak)
class MesinMimpiIndah(MesinMimpi):
    """
    Subclass yang khusus menghasilkan mimpi indah.
    Mewarisi dari MesinMimpi.
    """
    def __init__(self, id_mesin, durasi_menit, tema_mimpi):
        # 4. SUPER() - Memanggil __init__ dari Superclass
        # Ini untuk menginisiasi atribut id_mesin dan durasi_menit
        super().__init__(id_mesin, durasi_menit)
        
        # Atribut tambahan khusus subclass ini
        self.tema_mimpi = tema_mimpi
        print(f"-> Tema dikonfigurasi: {self.tema_mimpi}")

    # 3. OVERRIDE (Menimpa Metode)
    def mulai(self):
        """
        Meng-override metode 'mulai' dari superclass.
        Kita tambahkan fungsionalitas baru.
        """
        # 4. SUPER() - Memanggil metode 'mulai' dari Superclass
        # Kita tetap ingin fungsionalitas aslinya (mengaktifkan daya)
        super().mulai() 
        
        # Fungsionalitas tambahan khusus MesinMimpiIndah
        print(f"Mesin {self.id_mesin}: Menambahkan visual '{self.tema_mimpi}'...")
        print("-> Suara menenangkan diputar.")

    # 3. OVERRIDE (Menimpa Metode)
    def tampilkan_laporan(self):
        """Meng-override metode laporan untuk info lebih detail."""
        print(f"--- Laporan Mesin Mimpi Indah ({self.id_mesin}) ---")
        # Kita tidak panggil super() di sini, kita buat laporan kustom
        print(f"Status Daya: {'Aktif' if self._daya_aktif else 'Nonaktif'}")
        print(f"Tema Aktif: {self.tema_mimpi}")


# 2. SUBCLASS LAIN (Kelas Anak)
class MesinMimpiBuruk(MesinMimpi):
    """
    Subclass yang khusus menghasilkan mimpi buruk (untuk latihan fobia).
    Mewarisi dari MesinMimpi.
    """
    def __init__(self, id_mesin, durasi_menit, level_intensitas):
        # 4. SUPER() - Memanggil __init__ dari Superclass
        super().__init__(id_mesin, durasi_menit)
        
        self.level_intensitas = level_intensitas
        print(f"-> Intensitas diatur ke: {self.level_intensitas}")

    # 3. OVERRIDE (Menimpa Metode)
    def mulai(self):
        """Meng-override metode 'mulai'."""
        super().mulai()
        print(f"Mesin {self.id_mesin}: Memulai skenario intensitas {self.level_intensitas}...")
        print("-> Filter keamanan aktif.")
        
    def picu_kejutan_acak(self):
        """Metode khusus yang hanya ada di subclass ini."""
        if self._daya_aktif:
            skenario_kejutan = random.choice(["Jatuh", "Dikejar", "Tersesat"])
            print(f"Mesin {self.id_mesin}: Peringatan! Memicu skenario '{skenario_kejutan}'.")
        else:
            print(f"Mesin {self.id_mesin}: Tidak bisa memicu kejutan, mesin nonaktif.")


# --- DEMONSTRASI PENGGUNAAN ---

print("=== Sesi 1: Mimpi Indah ===")
# Membuat objek dari subclass MesinMimpiIndah
dream_1 = MesinMimpiIndah(id_mesin="DM-001", durasi_menit=45, tema_mimpi="Terbang di Awan")
dream_1.mulai() # Ini memanggil metode 'mulai' yang sudah di-override
print("...")
dream_1.tampilkan_laporan() # Ini memanggil 'tampilkan_laporan' yang di-override

print("\n=== Sesi 2: Mimpi Buruk (Latihan) ===")
# Membuat objek dari subclass MesinMimpiBuruk
nightmare_1 = MesinMimpiBuruk(id_mesin="DM-X03", durasi_menit=15, level_intensitas=3)
nightmare_1.mulai() # Memanggil metode 'mulai' yang di-override
print("...")
nightmare_1.picu_kejutan_acak() # Memanggil metode khusus subclass
print("...")
# Memanggil metode 'tampilkan_laporan' YANG ASLI dari superclass
# karena kita TIDAK meng-override-nya di MesinMimpiBuruk
nightmare_1.tampilkan_laporan()