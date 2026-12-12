# MASAK.IN-
Masak.in: aplikasi desktop berbasis Python (tkinter + customtkinter) untuk mencari resep, mencocokkan resep dengan bahan yang kamu punya, menyimpan favorit, dan mencatat daftar belanja.

## Fitur

| Menu | Kegunaan |
|---|---|
| **Login** | Masuk ke aplikasi dengan username dan password |
| **Cari Resep** | Cari resep berdasarkan nama masakan atau bahan. Hasil tampil dalam tabel bersama foto masakan, lalu klik dua kali untuk melihat detail |
| **Bahan di Rumah** | Pilih bahan yang dimiliki (kartu bergambar dengan checkbox), lalu lihat kartu resep yang cocok beserta bahan yang tersedia dan yang kurang |
| **Favorit** | Resep favorit tampil sebagai kartu bergambar, dengan tombol **Lihat Resep** dan **Hapus** (dengan konfirmasi) |
| **Daftar Belanja** | Tambahkan semua bahan satu resep lewat tombol di popup detail resep. Barang tampil sebagai kartu bergambar dengan tombol **Hapus** (dengan konfirmasi) |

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
└── gambar/              # Folder gambar (background, logo, hiasan, foto bahan, foto masakan)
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

**Cari Resep.** Kata yang diketik dipecah menjadi beberapa kata. Sebuah resep dianggap cocok jika **semua kata** ditemukan pada gabungan nama dan bahannya. Foto masakan dicari di folder `gambar` berdasarkan nama resep. Saat kotak pencarian kosong, semua resep ditampilkan.

**Bahan di Rumah.** Setiap bahan resep dikenali namanya, lalu dibagi menjadi bahan yang **ada** dan yang **kurang**. Hasil diurutkan: resep dengan bahan kurang paling sedikit tampil paling atas, dan jika sama, yang bahan cocoknya paling banyak. Setiap hasil tampil sebagai kartu dengan foto masakan (atau foto bahan pertama jika foto masakan belum ada). Klik dua kali kartu untuk membuka detail.

**Favorit.** Yang disimpan ke file hanya nama resep. Saat aplikasi dibuka, nama dicocokkan kembali ke `data_resep.py` untuk mendapatkan resep lengkap. Resep yang sama tidak bisa disimpan dua kali. Setiap kartu punya tombol **Lihat Resep** (membuka popup detail) dan **Hapus** (meminta konfirmasi dulu).

**Daftar Belanja.** Barang masuk ke daftar lewat tombol **Tambah ke Daftar Belanja** di popup detail resep. Tombol ini menambahkan seluruh bahan resep tersebut, tetapi barang yang tulisannya **persis sama** dengan yang sudah ada di daftar tidak dimasukkan lagi. Aturan ini hanya berlaku untuk daftar belanja. Fitur Bahan di Rumah dan Cari Resep tidak terpengaruh. Setiap barang tampil sebagai kartu dengan foto bahan (jika ditemukan) dan tombol **Hapus** yang meminta konfirmasi terlebih dahulu.

Contoh:

1. Buka resep **Sup Ayam Sayur**, klik *Tambah ke Daftar Belanja*. Semua bahannya masuk, termasuk "Bawang putih 3 siung".
2. Klik tombol yang sama sekali lagi pada resep yang sama. Tidak ada yang bertambah, karena semua tulisannya sudah ada.
3. Buka resep **Capcay Sederhana**, klik tombol yang sama. "Bawang putih 3 siung" **tidak masuk lagi** (tulisannya sama), sedangkan bahan lain yang belum ada, seperti "Kol 1/4 buah", tetap masuk.
4. Buka resep **Tumis Kangkung Bawang Putih**. "Bawang putih 4 siung" **tetap masuk**, karena tulisannya berbeda dari "Bawang putih 3 siung".

## Folder Gambar

Folder `gambar` harus berada di sebelah file `.py`, dengan nama file seperti berikut:

- **Login:** `bg_login.png`, `logo.png`
- **Background halaman:** `bg_cari resep.png`, `bg_bahan dirumah.png`, `bg_favorit.png`, `bg_belanja.png`
- **Hiasan:** `deco_menjalar.png`, `deco_daun.png`, `deco_kilau.png`, `deco_ranting.png`, `deco_percik.png`, `deco_pot_tanaman.png`
- **Foto bahan:** satu foto per bahan, misalnya `terong.png`, `tomat.jpg`, `bawang merah.png`
- **Foto masakan:** satu foto per resep, dengan nama file sama dengan nama resep, misalnya `Terong Balado.png` atau `Oseng Tahu Tempe.jpg`

Format yang didukung: `.png`, `.jpg`, `.jpeg` (fitur Bahan di Rumah dan Daftar Belanja juga mendukung `.webp` dan `.bmp`). Huruf besar-kecil dan spasi pada nama file tidak berpengaruh.

Perilaku jika gambar tidak ditemukan:

- `login.py` akan **error** jika `bg_login.png` atau `logo.png` tidak ada.
- `app_utama.py` tetap berjalan dengan latar krem polos.
- Cari Resep menampilkan kotak pesan error jika folder `gambar` tidak ada, dan baris resep tampil tanpa foto jika fotonya tidak ketemu.
- Bahan di Rumah dan Daftar Belanja menampilkan tulisan "Foto belum tersedia" atau "Gambar belum tersedia" untuk foto yang tidak ketemu.
- Favorit menampilkan kartu tanpa foto.

## Catatan dan Keterbatasan

- Username dan password ditulis langsung di kode (`login.py`). Ini cukup untuk tugas, tetapi tidak aman untuk aplikasi sungguhan.
- Pencocokan bahan hanya melihat **jenis** bahan, bukan takarannya.
- Pengecekan barang dobel di daftar belanja membandingkan **tulisan persis**, jadi "Bawang putih 3 siung" dan "Bawang putih 4 siung" dianggap dua barang berbeda dan tidak digabung.
- Foto di Daftar Belanja dicari dari nama bahan setelah takarannya dibuang. Takaran dengan satuan yang belum terdaftar (misalnya "potong", "papan", "bonggol", "genggam") atau berbentuk pecahan ("1/4") membuat nama bahan tidak terbaca, sehingga fotonya tidak muncul.
- Jumlah resep baru 10. Resep baru dapat ditambahkan di `data_resep.py`.
- Fitur penyesuaian layar (`skala_layar.py`) memakai pustaka Windows. Pada sistem lain, fungsi ini berhenti dan ukuran bawaan dipakai.

## Pembuat

- Fauzia Mecca Khoirunnisa (26031554115)
- Nira Oktavia Agusna (26031554014)
- Naura Kamilatun Nisa' (26031554141)

## Dosen Pengampu

- Dr. Atik Wintarti, M.Kom.
- Sabrina Amalialevi, S.Kom., M.Kom.
