# ==========================================
# BAGIAN ANGGOTA A: Tambah & Tampilkan Tugas
# ==========================================
def tambah_tugas(daftar_tugas, validasi_judul_fn):
    """Menambahkan tugas baru setelah judul divalidasi."""
    judul = input("Masukkan judul tugas baru: ")

    if not validasi_judul_fn(judul):
        print("Error: Judul tugas tidak boleh kosong!")
        return

    daftar_tugas.append({
        "judul": judul.strip(),
        "selesai": False
    })
    print(f"Tugas '{judul.strip()}' berhasil ditambahkan.")


def tampilkan_tugas(daftar_tugas):
    """Menampilkan seluruh daftar tugas beserta statusnya."""
    print("\n=== DAFTAR TUGAS ===")
    if not daftar_tugas:
        print("Belum ada tugas.")
        return

    for indeks, tugas in enumerate(daftar_tugas, start=1):
        status = "Selesai" if tugas["selesai"] else "Belum Selesai"
        print(f"{indeks}. [{status}] {tugas['judul']}")
