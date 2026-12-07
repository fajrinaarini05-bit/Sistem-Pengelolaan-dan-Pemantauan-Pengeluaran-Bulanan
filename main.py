from datetime import date, datetime

FILE = "pengeluaran.txt" # data disimpan di file teks ini

NAMA_BULAN = [
    "", "Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember",
]


def rupiah(angka):
    return"Rp " + f"{angka:, }".replace(",", ".")

def tampil_tanggal(tanggal):
    """ubah '2026-11-25' menjadi '25-11-2026"""
    return tanggal[8:10] + "-" + tanggal[5:7] + "-" + tanggal[:4]

def baca_data():
    """Baca semua baris. Format tiap baris: tanggal, item, jumlah"""
    data = []
    try:
        with open(FILE, "r") as f:
            for baris in f:
                tanggal, item, jumlah = baris.strip().split(",")
                data.append((tanggal,item, int(jumlah)))
    except FileNotFoundError:
        pass # file be
    return sorted (data)

def minta_tanggal():
    """Minta tanggal dari user. Kosong = hari ini. Format: 25-11-2026"""
    while True:
        teks = input("Tanggal: ").strip()
        if teks == "":
            return str(date.today())
        try:
            return str(datetime.strptime(teks, "%d-%m-%Y").date())
        except ValueError:
            print("Format salah. Contoh yang benar: 25-11-2026")

def tambah():
    tanggal = minta_tanggal()
    print("\nMengisi pengeluaran tanggal", tampil_tanggal(tanggal))
    print("Kosongkan nama lalu Enter untuk selesai.")
    while True:
        item = input("Pengeluaran untuk apa?").strip().replace(",", " ")
        if item == "":
            break
        try:
            jumlah = int(input("Berapa rupiah?"))
        except ValueError:
            print("Masukkan angka saja, contoh 12000")
            continue
        with open(FILE, "a") as f:
            f.write(f"{tanggal}, {item}, {jumlah}\n")
        print("Tersimpan:", item, rupiah(jumlah))

def lihat_per_tanggal():
    tanggal = minta_tanggal()
    total = 0
    print("\nPengeluaran tanggal", tampil_tanggal(tanggal))
    for tgl, item, jumlah in baca_data():
        if tgl == tanggal:
            print(f"- {item}: {rupiah(jumlah)}")
            total += jumlah
        if total == 0:
            print("(tidak ada pengeluaran)")
        print("Total hari itu:", rupiah(total))

def rekap_semua_bulan():
    """Total pengeluaran dari setiap bulan yang ada datanya"""
    total_per_bulan = {}
    for tanggal, item, jumlah in baca_data():
        bulan = tanggal[:7] # '2026-11'
        total_per_bulan[bulan] = total_per_bulan.get(bulan, 0) + jumlah

    if not total_per_bulan:
        print("\nBelum ada data")
        return

    print("\n=== REKAP PER BULAN ===")
    semua = 0 
    for bulan in sorted(total_per_bulan):
        nama = NAMA_BULAN[int(bulan[5:7])]
        tahun = bulan[:4]
        print(f"{nama} {tahun}: {rupiah(total_per_bulan[bulan])}")
        semua += total_per_bulan[bulan]
    print("--------------")
    print("Total semua bulan:", rupiah(semua))

def detail_bulan():
    while True:
        teks = input("Bulan apa? : ").strip()
        if teks == "":
            bulan = str(date.today())[7]
            break
        try:
            bulan = datetime.strptime(teks, "%m-%Y").strftime("%Y-%m")
            break
        except ValueError:
            print("Format salah. Contoh yang benar: 11-2026")

    nama = NAMA_BULAN[int(bulan[5:7])]
    print(f"\nPengeluaran {nama} {bulan[4:1]}")
    total = 0 
    for tanggal, item, jumlah in baca_data():
        if tanggal.startswirh(bulan):
            print(f"{tampil_tanggal(tanggal)} {item}: {rupiah(jumlah)}")
            total += jumlah
        if total == 0:
            print("(Tidak ada pengeluaran)")
            print("TOTAL BULAN INI: ", rupiah(total))


# ----- PROGRAM UTAMA -----

while True:
    print("\n === PENCATAT PENGELUARAN === ")
    print("1. Tambah pengeluaran (pilih tanggal)")
    print("2. Lihat pengeluaran per tanggal")
    print("3. Rekap semua bulan")
    print("4. Detail satu bulan")
    print("0. Keluar")
    pilih = input("Pilih: ")

    if pilih == "1":
        tambah()
    elif pilih == "2":
        lihat_per_tanggal()
    elif pilih == "3":
        rekap_semua_bulan()
    elif pilih == "4":
        detail_bulan()
    elif pilih == "0":
        break
    else :
        print("Pilihan tidak ada")
