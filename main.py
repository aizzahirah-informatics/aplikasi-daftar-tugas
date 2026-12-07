from anggota_a import tambah_tugas, tampilkan_tugas
from anggota_b import validasi_judul, tandai_selesai

# Struktur penyimpanan daftar tugas
daftar_tugas = []


def main():
    while True:
        print("\n--- MENU APLIKASI DAFTAR TUGAS ---")
        print("1. Tambah Tugas Baru")
        print("2. Tampilkan Daftar Tugas")
        print("3. Tandai Tugas Selesai")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            tambah_tugas(daftar_tugas, validasi_judul)
        elif pilihan == "2":
            tampilkan_tugas(daftar_tugas)
        elif pilihan == "3":
            tandai_selesai(daftar_tugas, lambda: tampilkan_tugas(daftar_tugas))
        elif pilihan == "4":
            print("Program selesai. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih angka 1 sampai 4.")


if __name__ == "__main__":
    main()
