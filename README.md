# MASAK.IN-
Masak.in: aplikasi desktop berbasis Python (tkinter + customtkinter) untuk mencari resep, mencocokkan resep dengan bahan yang kamu punya, menyimpan favorit, dan mencatat daftar belanja.

## Fitur

| Menu | Kegunaan |
|---|---|
| **Login** | Masuk ke aplikasi dengan username dan password |
| **Cari Resep** | Cari resep berdasarkan nama masakan atau bahan, lalu klik dua kali untuk melihat detail |
| **Bahan di Rumah** | Pilih bahan yang dimiliki (bergambar), lalu lihat resep yang cocok beserta bahan yang masih kurang |
| **Favorit** | Simpan dan hapus resep kesukaan |
| **Daftar Belanja** | Tambahkan bahan dari resep ke daftar belanja, dan hapus barang yang sudah dibeli |

Favorit dan daftar belanja **tersimpan otomatis**, jadi tidak hilang saat aplikasi ditutup.

## Teknologi

- Python 3
- `tkinter` (bawaan Python): widget dasar seperti tombol, tabel, dan kotak teks
- `customtkinter`: tampilan modern (tombol bulat, kartu)
- `Pillow` (PIL): membuka dan mengolah gambar
- `json` dan `pathlib` (bawaan Python): penyimpanan data dan pengelolaan lokasi file

## Cara Menjalankan

1. Pastikan Python 3 sudah terpasang.
2. Pasang library yang dibutuhkan:

   ```bash
   pip install customtkinter pillow
   ```

   Gunakan Pillow versi 9.1 ke atas, karena kode memakai `Image.Resampling`.

3. Pastikan folder `gambar` ada di sebelah file `.py` (lihat bagian Folder Gambar).
4. Jalankan dari file pintu masuk:

   ```bash
   python main.py
   ```

5. Masuk dengan akun berikut:

   | Username | Password |
   |---|---|
   | `admin` | `1234` |

## Struktur Proyek

```
masakin/
├── main.py              # Pintu masuk: login dulu, lalu halaman utama
├── login.py             # Tampilan dan logika login
├── skala_layar.py       # Menyesuaikan ukuran jendela agar muat di layar
├── app_utama.py         # Kerangka halaman utama (sidebar, background, kartu)
├── tab_beranda.py       # Fitur Cari Resep
├── tab_punya.py         # Fitur Bahan di Rumah
├── tab_favorit.py       # Fitur Favorit
├── tab_belanja.py       # Fitur Daftar Belanja
├── detail_resep.py      # Jendela popup detail resep
├── data_resep.py        # Data: daftar bahan dan 10 resep
├── simpan_data.py       # Membaca dan menulis data pengguna ke JSON
├── data_pengguna.json   # Tempat favorit dan daftar belanja disimpan
└── gambar/              # Folder gambar (background, logo, hiasan, foto bahan)
```

## Alur Program

```
main.py
  └─ LoginApp (login.py)
        └─ login benar → MainApp (app_utama.py)
                           ├─ tab_beranda ─┐
                           ├─ tab_punya ───┼─→ detail_resep
                           ├─ tab_favorit ─┘      │
                           └─ tab_belanja ←───────┘ (tombol di popup)

data_resep.py  = sumber data resep
simpan_data.py = penyimpan data ke data_pengguna.json
```

`app_utama.py` berperan sebagai **bingkai** (sidebar, background, perpindahan halaman), sedangkan setiap file `tab_*.py` berperan sebagai **isi** satu fitur. Pembagian ini membuat tiap fitur bisa diubah tanpa mengganggu yang lain.

## Cara Kerja Singkat

**Penyimpanan data.** `simpan_data.py` punya tiga fungsi: `_baca` (membaca isi file JSON), `muat` (mengambil satu data, dipanggil sekali saat aplikasi dibuka), dan `simpan` (menulis data, dipanggil setiap ada perubahan).

**Cari Resep.** Kata yang diketik dipecah menjadi beberapa kata. Sebuah resep dianggap cocok jika **semua kata** ditemukan pada gabungan nama dan bahannya.

**Bahan di Rumah.** Setiap bahan resep dikenali namanya, lalu dibagi menjadi bahan yang **ada** dan yang **kurang**. Hasil diurutkan: resep dengan bahan kurang paling sedikit tampil paling atas, dan jika sama, yang bahan cocoknya paling banyak.

**Favorit.** Yang disimpan ke file hanya nama resep. Saat aplikasi dibuka, nama dicocokkan kembali ke `data_resep.py` untuk mendapatkan resep lengkap.

**Daftar Belanja.** Bahan yang sudah ada di daftar tidak ditambahkan dua kali.

## Folder Gambar

Folder `gambar` harus berada di sebelah file `.py`, dengan nama file seperti berikut:

- **Login:** `bg_login.png`, `logo.png`
- **Background halaman:** `bg_cari resep.png`, `bg_bahan dirumah.png`, `bg_favorit.png`, `bg_belanja.png`
- **Hiasan:** `deco_menjalar.png`, `deco_daun.png`, `deco_kilau.png`, `deco_ranting.png`, `deco_percik.png`, `deco_pot_tanaman.png`
- **Foto bahan:** satu foto per bahan, misalnya `terong.png`, `tomat.jpg`, `bawang merah.png`
- **Foto bahan:** satu foto per bahan, misalnya `terong.png`, `tomat.jpg`, `bawang merah.png`

Perilaku jika gambar tidak ditemukan:

- `login.py` akan **error** jika `bg_login.png` atau `logo.png` tidak ada.
- `app_utama.py` tetap berjalan dengan latar krem polos.
- Fitur Bahan di Rumah menampilkan tulisan "Foto belum tersedia" untuk foto yang tidak ketemu.

## Catatan dan Keterbatasan

- Username dan password ditulis langsung di kode (`login.py`). Ini cukup untuk tugas, tetapi tidak aman untuk aplikasi sungguhan.
- Pencocokan bahan hanya melihat **jenis** bahan, bukan takarannya.
- Jumlah resep baru 10. Resep baru dapat ditambahkan di `data_resep.py`.
- Fitur penyesuaian layar (`skala_layar.py`) memakai pustaka Windows. Pada sistem lain, fungsi ini berhenti dan ukuran bawaan dipakai.

## Pembuat

- Fauzia Mecca Khoirunnisa (26031554115)
- Nira Oktavia Agusna (26031554014)
- Naura Kamilatun Nisa' (26031554141)

## Dosen Pengampu

- Dr. Atik Wintarti, M.Kom.
- Sabrina Amalialevi, S.Kom., M.Kom.
