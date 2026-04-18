import os
os.system('cls')

def domino(daftar_kartu):
    susunan = []

    for kartu_sekarang in daftar_kartu:
        if susunan == []:
            susunan.append(kartu_sekarang)
        else:
            kartu_terakhir = susunan[-1]

            # cek kecocokan
            if kartu_sekarang[0] == kartu_terakhir[1]:
                kartu_cocok = kartu_sekarang
            elif kartu_sekarang[1] == kartu_terakhir[1]:
                kartu_cocok = (kartu_sekarang[1], kartu_sekarang[0])
            else:
                kartu_cocok = None

            # cek jumlah
            if kartu_cocok != None:
                jumlah_baru = kartu_cocok[0] + kartu_cocok[1]
                jumlah_lama = kartu_terakhir[0] + kartu_terakhir[1]

                # kalau jumlah sama -> kartu baru tidak dimasukkan
                if jumlah_baru != jumlah_lama:
                    susunan.append(kartu_cocok)

    # hitung total
    total_nilai = 0
    for kartu in susunan:
        total_nilai = total_nilai + kartu[0] + kartu[1]

    # cek kelipatan 5
    if total_nilai % 5 == 0:
        susunan.reverse()

    return susunan


# PROGRAM UTAMA
daftar_kartu = []

jumlah = int(input("Masukkan jumlah kartu: "))

for i in range(jumlah):

    angka_pertama = int(input("Masukkan angka pertama: "))
    while angka_pertama < 1 or angka_pertama > 6:
        print("angka yang dimasukkan antara 1-6")
        angka_pertama = int(input("Masukkan angka pertama: "))

    angka_kedua = int(input("Masukkan angka kedua: "))
    while angka_kedua < 1 or angka_kedua > 6:
        print("angka yang dimasukkan antara 1-6")
        angka_kedua = int(input("Masukkan angka kedua: "))
    print()
    daftar_kartu.append((angka_pertama, angka_kedua))

hasil = domino(daftar_kartu)
print("Susunan akhir kartu:", hasil)