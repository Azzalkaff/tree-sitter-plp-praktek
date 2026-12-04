# Contoh program kecil: pengelola nilai mahasiswa.

import os
import sys
from pathlib import Path


class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim
        self.nilai = []

    def tambah_nilai(self, angka):
        if angka < 0 or angka > 100:
            raise ValueError("nilai harus 0 sampai 100")
        self.nilai.append(angka)

    def rata_rata(self):
        if len(self.nilai) == 0:
            return 0
        return sum(self.nilai) / len(self.nilai)

    def tertinggi(self):
        if not self.nilai:
            return None
        return max(self.nilai)

    def terendah(self):
        if not self.nilai:
            return None
        return min(self.nilai)

    def __str__(self):
        return f"{self.nama} ({self.nim})"


def predikat(rata):
    if rata >= 85:
        return "A"
    elif rata >= 70:
        return "B"
    elif rata >= 55:
        return "C"
    elif rata >= 40:
        return "D"
    else:
        return "E"


def baca_data(path):
    hasil = []
    with open(path, "r") as f:
        for baris in f:
            baris = baris.strip()
            if not baris:
                continue
            bagian = baris.split(",")
            nama = bagian[0]
            nim = bagian[1]
            mhs = Mahasiswa(nama, nim)
            for angka in bagian[2:]:
                mhs.tambah_nilai(int(angka))
            hasil.append(mhs)
    return hasil


def urutkan(daftar):
    return sorted(daftar, key=lambda m: m.rata_rata(), reverse=True)


def cari(daftar, kata):
    ditemukan = []
    for m in daftar:
        if kata.lower() in m.nama.lower():
            ditemukan.append(m)
    return ditemukan


def cetak_laporan(daftar):
    print("=" * 40)
    print("LAPORAN NILAI")
    print("=" * 40)
    nomor = 1
    for m in urutkan(daftar):
        rata = m.rata_rata()
        print(nomor, m, round(rata, 2), predikat(rata))
        nomor += 1


def statistik(daftar):
    semua = []
    for m in daftar:
        semua.extend(m.nilai)
    if not semua:
        return {}
    return {
        "jumlah": len(semua),
        "rata": sum(semua) / len(semua),
        "max": max(semua),
        "min": min(semua),
    }


def simpan(daftar, path):
    with open(path, "w") as f:
        for m in daftar:
            f.write(f"{m.nama},{m.nim},{m.rata_rata()}\n")


def main():
    if len(sys.argv) < 2:
        print("pemakaian: python besar.py data.csv")
        return
    path = Path(sys.argv[1])
    if not path.exists():
        print("file tidak ditemukan:", path)
        return
    daftar = baca_data(path)
    cetak_laporan(daftar)
    print(statistik(daftar))
    simpan(daftar, "hasil.csv")


if __name__ == "__main__":
    main()