import re
from pathlib import Path
from typing import Dict, List, Optional


def bersihkan_dan_pecah_teks(teks: str) -> List[str]:
    """
    Membersihkan tanda baca pada teks, mengubah huruf menjadi huruf kecil,
    lalu memecahnya menjadi daftar (list) kata.

    Kontrak:
        - Prasyarat: `teks` bertipe `str` (jika bukan `str`, akan dikonversi atau
          dianggap kosong dengan aman).
        - Pascasyarat: Mengembalikan `list` berisi kata-kata berhuruf kecil
          tanpa tanda baca; mengembalikan `[]` jika `teks` kosong atau tidak
          mengandung kata.
    """
    if not isinstance(teks, str):
        return []

    teks_bersih = teks.strip().lower()
    if not teks_bersih:
        return []

    # Mengambil urutan huruf/angka/underscore sebagai token kata
    daftar_kata: List[str] = re.findall(r"[a-z0-9_]+", teks_bersih)
    return daftar_kata


def hitung_frekuensi_kata(daftar_kata: List[str]) -> Dict[str, int]:
    """
    Menghitung jumlah kemunculan setiap kata dari daftar kata menggunakan
    kamus (dictionary).

    Kontrak:
        - Prasyarat: `daftar_kata` adalah `list` berisi `str`.
        - Pascasyarat: Mengembalikan `dict` dengan pasangan `{kata: jumlah}`;
          mengembalikan `{}` jika `daftar_kata` kosong.
    """
    if not isinstance(daftar_kata, list):
        return {}

    frekuensi: Dict[str, int] = {}
    for kata in daftar_kata:
        if isinstance(kata, str) and kata:
            frekuensi[kata] = frekuensi.get(kata, 0) + 1

    return frekuensi


def baca_berkas_teks(lokasi_berkas: str) -> Optional[str]:
    """
    Membaca isi berkas teks secara aman tanpa menghentikan program jika terjadi
    kesalahan I/O atau berkas tidak ditemukan.

    Kontrak:
        - Prasyarat: `lokasi_berkas` adalah `str` jalur berkas yang valid/tidak kosong.
        - Pascasyarat: Mengembalikan isi berkas bertipe `str` jika berhasil, atau
          `None` jika masukan tidak valid atau berkas gagal dibaca.
    """
    if not isinstance(lokasi_berkas, str) or not lokasi_berkas.strip():
        print("[Peringatan] Jalur berkas tidak boleh kosong.")
        return None

    path = Path(lokasi_berkas.strip())
    try:
        if not path.exists():
            print(f"[Peringatan] Berkas '{path}' tidak ditemukan.")
            return None
        if not path.is_file():
            print(f"[Peringatan] '{path}' bukan berkas yang valid.")
            return None

        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        print(f"[Peringatan] Gagal membaca berkas: {error}")
        return None


def simpan_hasil_ke_berkas(frekuensi: Dict[str, int], lokasi_tujuan: str) -> bool:
    """
    Menyimpan rekap frekuensi kata ke berkas teks secara terurut.

    Kontrak:
        - Prasyarat: `frekuensi` bertipe `dict` (`str -> int`), `lokasi_tujuan`
          bertipe `str` non-kosong.
        - Pascasyarat: Mengembalikan `True` jika berkas berhasil ditulis, atau
          `False` jika masukan tidak valid atau penulisan gagal.
    """
    if not isinstance(frekuensi, dict):
        print("[Peringatan] Data frekuensi tidak valid.")
        return False

    if not isinstance(lokasi_tujuan, str) or not lokasi_tujuan.strip():
        print("[Peringatan] Nama/jalur berkas tujuan tidak boleh kosong.")
        return False

    path = Path(lokasi_tujuan.strip())
    try:
        baris_laporan: List[str] = ["=== REKAP FREKUENSI KATA ==="]
        if not frekuensi:
            baris_laporan.append("(Tidak ada kata / data kosong)")
        else:
            # Urutkan dari frekuensi tertinggi, lalu abjad
            hasil_urut = sorted(
                frekuensi.items(),
                key=lambda item: (-item[1], item[0])
            )
            for kata, jumlah in hasil_urut:
                baris_laporan.append(f"{kata}: {jumlah}")

        path.write_text("\n".join(baris_laporan) + "\n", encoding="utf-8")
        return True
    except OSError as error:
        print(f"[Peringatan] Gagal menyimpan berkas: {error}")
        return False


def tampilkan_hasil(frekuensi: Dict[str, int]) -> None:
    """
    Menampilkan hasil frekuensi kata ke layar konsol.

    Kontrak:
        - Prasyarat: `frekuensi` bertipe `dict`.
        - Pascasyarat: Mencetak tabel/daftar frekuensi ke stdout; tidak
          mengubah data masukan.
    """
    print("\n--- Hasil Frekuensi Kata ---")
    if not frekuensi:
        print("Data kosong atau tidak ditemukan kata yang valid.")
        return

    hasil_urut = sorted(frekuensi.items(), key=lambda item: (-item[1], item[0]))
    for kata, jumlah in hasil_urut:
        print(f"- {kata}: {jumlah}")


def jalankan_program() -> None:
    """
    Mengatur alur interaksi pengguna dan validasi pilihan menu tanpa crash.

    Kontrak:
        - Prasyarat: Dipanggil sebagai titik masuk utama program.
        - Pascasyarat: Menjalankan loop menu hingga pengguna memilih keluar,
          menangani input tidak valid atau EOF/KeyboardInterrupt dengan aman.
    """
    teks_terakhir: str = ""

    while True:
        print("\n=== PENGHITUNG FREKUENSI KATA ===")
        print("1. Masukkan teks langsung")
        print("2. Baca teks dari berkas (.txt)")
        print("3. Simpan hasil terakhir ke berkas (.txt)")
        print("4. Keluar")

        try:
            pilihan = input("Pilih menu (1-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nProgram dihentikan oleh pengguna. Sampai jumpa!")
            break

        if pilihan == "1":
            try:
                teks_input = input("Masukkan teks: ")
            except (EOFError, KeyboardInterrupt):
                print("\nInput dibatalkan, kembali ke menu.")
                continue

            teks_terakhir = teks_input
            daftar_kata = bersihkan_dan_pecah_teks(teks_terakhir)
            frekuensi = hitung_frekuensi_kata(daftar_kata)
            tampilkan_hasil(frekuensi)

        elif pilihan == "2":
            try:
                jalur_baca = input("Masukkan nama/jalur berkas teks: ")
            except (EOFError, KeyboardInterrupt):
                print("\nInput dibatalkan, kembali ke menu.")
                continue

            isi_berkas = baca_berkas_teks(jalur_baca)
            if isi_berkas is not None:
                teks_terakhir = isi_berkas
                daftar_kata = bersihkan_dan_pecah_teks(teks_terakhir)
                frekuensi = hitung_frekuensi_kata(daftar_kata)
                tampilkan_hasil(frekuensi)

        elif pilihan == "3":
            try:
                jalur_simpan = input("Masukkan nama berkas keluaran (mis. hasil.txt): ")
            except (EOFError, KeyboardInterrupt):
                print("\nInput dibatalkan, kembali ke menu.")
                continue

            daftar_kata = bersihkan_dan_pecah_teks(teks_terakhir)
            frekuensi = hitung_frekuensi_kata(daftar_kata)
            if simpan_hasil_ke_berkas(frekuensi, jalur_simpan):
                print(f"Hasil berhasil disimpan ke '{jalur_simpan.strip()}'.")

        elif pilihan == "4":
            print("Terima kasih telah menggunakan program.")
            break

        else:
            print("[Peringatan] Pilihan tidak valid. Silakan masukkan angka 1 sampai 4.")


if __name__ == "__main__":
    jalankan_program()