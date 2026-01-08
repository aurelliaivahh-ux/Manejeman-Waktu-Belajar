# Program Manajemen Waktu Belajar dengan Peringatan

daftar_tugas = []   # array (list) untuk menyimpan semua tugas

while True:
    print("\n=== MENU MANAJEMEN WAKTU BELAJAR ===")
    print("1. Tambah Jadwal Belajar")
    print("2. Lihat Jadwal Belajar")
    print("3. Tandai Tugas Selesai")
    print("4. Keluar Program")

    pilihan_menu = input("Pilih menu (1-4): ")

    # Menu 1: Tambah jadwal belajar
    if pilihan_menu == "1":
        nama_tugas = input("Masukkan nama tugas: ")
        durasi_belajar = input("Masukkan durasi belajar (menit): ")
        prioritas_tugas = input("Masukkan prioritas (Tinggi/Sedang/Rendah): ")

        tugas = {
            "nama": nama_tugas,
            "durasi": durasi_belajar,
            "prioritas": prioritas_tugas,
            "status": "Belum Selesai"
        }

        daftar_tugas.append(tugas)
        print("Jadwal belajar berhasil ditambahkan")

    # Menu 2: Lihat jadwal + peringatan
    elif pilihan_menu == "2":
        if len(daftar_tugas) == 0:
            print("Belum ada jadwal belajar")
        else:
            for tugas in daftar_tugas:
                print("\nNama Tugas :", tugas["nama"])
                print("Durasi     :", tugas["durasi"], "menit")
                print("Prioritas  :", tugas["prioritas"])
                print("Status     :", tugas["status"])

                # Peringatan jika tugas belum selesai
                if tugas["status"] == "Belum Selesai":
                    print("⚠️  Peringatan: Tugas ini belum diselesaikan")

    # Menu 3: Tandai tugas selesai
    elif pilihan_menu == "3":
        nama_tugas = input("Masukkan nama tugas yang selesai: ")
        ditemukan = False

        for tugas in daftar_tugas:
            if tugas["nama"] == nama_tugas:
                tugas["status"] = "Selesai"
                ditemukan = True
                print("Tugas berhasil ditandai selesai")

        if not ditemukan:
            print("Tugas tidak ditemukan")

    # Menu 4: Keluar
    elif pilihan_menu == "4":
        print("Terima kasih telah menggunakan program")
        break

    # Pilihan tidak valid
    else:
        print("Pilihan tidak valid, silakan coba lagi")
