### scope local dan scope global

### mendefinisikan sebuah variabel
namaKota = "Batam"

def rubahKota(namaBaru):
    global namaKota #agar fungsi dapat mengakses data variabel diluar fungsi(def)
    namaKota = namaBaru
    print("Alamat Kota pindah ke", namaBaru)

rubahKota("KL")
print("Alamat sekarang di", namaKota) ### jika tidak ada global diatas maka namaKota
                                      ### akan tetap menjadi Batam