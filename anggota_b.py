# ==========================================
# BAGIAN ANGGOTA B: Validasi & Status Selesai
# ==========================================
def validasi_judul(judul):
    """Memastikan judul tugas tidak kosong atau hanya berisi spasi."""
    if not judul or judul.strip() == "":
        return False
    return True


def tandai_selesai(daftar_tugas, tampilkan_tugas_fn):
    """Menandai tugas tertentu sebagai selesai berdasarkan nomor urut."""
    if not daftar_tugas:
        print("Daftar tugas masih kosong.")
        return

    tampilkan_tugas_fn()
    try:
        nomor = int(input("Masukkan nomor tugas yang sudah selesai: "))
        if 1 <= nomor <= len(daftar_tugas):
            daftar_tugas[nomor - 1]["selesai"] = True
            print(f"Tugas '{daftar_tugas[nomor - 1]['judul']}' ditandai selesai.")
        else:
            print("Nomor tugas tidak ditemukan.")
    except ValueError:
        print("Input tidak valid! Harap masukkan angka.")
