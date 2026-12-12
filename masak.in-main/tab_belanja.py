
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import re

from simpan_data import muat, simpan


# ==========================================
# PENGATURAN FOLDER DAN DATA
# ==========================================

folder_gambar = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "gambar"
)

daftar_belanja = muat("belanja") or []

area_kartu = None
gambar_belanja = []


# ==========================================
# NORMALISASI NAMA
# ==========================================

def normalisasi(nama):
    nama = os.path.basename(str(nama)).lower().strip()

    while True:
        baru, ekstensi = os.path.splitext(nama)

        if ekstensi.lower() in (
            ".png", ".jpg", ".jpeg", ".webp", ".bmp"
        ):
            nama = baru
        else:
            break

    nama = re.sub(r"\s+", " ", nama)
    nama = re.sub(r"[^a-z0-9 ]", "", nama)

    return nama.strip()


# ==========================================
# MEMISAHKAN NAMA BAHAN DARI JUMLAH
# ==========================================

def ambil_nama_bahan(item):

    nama = str(item).lower().strip()

    # Menghilangkan jumlah dan satuan di belakang nama
    nama = re.sub(
        r"\s+\d+(?:[.,]\d+)?\s*"
        r"(buah|ikat|siung|bungkus|kg|gram|gr|"
        r"g|ml|liter|liter|batang|lembar|butir|"
        r"sendok|sdt|sdm|pcs|pack)?$",
        "",
        nama,
        flags=re.IGNORECASE
    )

    return nama.strip()


# ==========================================
# ALIAS NAMA BAHAN
# ==========================================

ALIAS_BAHAN = {
    "terong": [
        "terong",
        "terong ungu"
    ],

    "cabai": [
        "cabai",
        "cabai merah",
        "cabe",
        "cabe merah"
    ],

    "tomat": [
        "tomat"
    ],

    "bawang merah": [
        "bawang merah"
    ],

    "bawang putih": [
        "bawang putih"
    ],

    "bayam": [
        "bayam",
        "bayam 1"
    ],

    "kangkung": [
        "kangkung"
    ],

    "sawi": [
        "sawi"
    ],

    "wortel": [
        "wortel"
    ],

    "kol": [
        "kol",
        "kubis"
    ],

    "buncis": [
        "buncis"
    ],

    "jagung": [
        "jagung",
        "jagung manis"
    ],

    "kentang": [
        "kentang"
    ],

    "tahu": [
        "tahu"
    ],

    "tempe": [
        "tempe"
    ],

    "ayam": [
        "ayam"
    ],

    "telur": [
        "telur"
    ],

    "tauge": [
        "tauge"
    ],

    "daun bawang": [
        "daun bawang"
    ],

    "seledri": [
        "seledri"
    ]
}


# ==========================================
# MENCARI GAMBAR DARI FOLDER GAMBAR
# ==========================================

def cari_gambar_bahan(nama_bahan):

    if not os.path.isdir(folder_gambar):
        print("Folder gambar tidak ditemukan:", folder_gambar)
        return None

    nama = ambil_nama_bahan(nama_bahan)
    target = normalisasi(nama)

    # Cari alias yang cocok dengan nama bahan
    kandidat = [nama]

    for nama_utama, daftar_alias in ALIAS_BAHAN.items():

        semua_nama = [nama_utama] + daftar_alias

        if target in [normalisasi(x) for x in semua_nama]:
            kandidat = semua_nama
            break

    kandidat_normal = [
        normalisasi(x)
        for x in kandidat
    ]

    ekstensi = (
        ".png", ".jpg", ".jpeg", ".webp", ".bmp"
    )

    try:
        daftar_file = sorted(os.listdir(folder_gambar))
    except OSError as error:
        print("Gagal membaca folder gambar:", error)
        return None

    # Pencarian nama yang cocok secara tepat
    for file in daftar_file:

        if not file.lower().endswith(ekstensi):
            continue

        nama_file = normalisasi(file)

        if nama_file in kandidat_normal:
            return os.path.join(folder_gambar, file)

    print("Gambar tidak ditemukan untuk:", nama_bahan)

    return None


# ==========================================
# TAMBAH BAHAN KE DAFTAR BELANJA
# ==========================================

def tambah_belanja(bahan):

    if isinstance(bahan, str):
        bahan = [bahan]

    for item in bahan:

        if isinstance(item, str):

            item = item.strip()

            if item and item not in daftar_belanja:
                daftar_belanja.append(item)

    simpan("belanja", daftar_belanja)

    refresh_belanja()


# ==========================================
# HAPUS BAHAN
# ==========================================

def hapus_belanja(item):

    if item not in daftar_belanja:
        return

    konfirmasi = messagebox.askyesno(
        "Hapus Barang",
        f"Hapus {item} dari daftar belanja?"
    )

    if konfirmasi:

        daftar_belanja.remove(item)

        simpan("belanja", daftar_belanja)

        refresh_belanja()


# ==========================================
# MEMBUAT KARTU BAHAN
# ==========================================

def buat_kartu(parent, item):

    global gambar_belanja

    kartu = tk.Frame(
        parent,
        bg="white",
        bd=1,
        relief="solid",
        padx=10,
        pady=10
    )

    kartu.pack(
        fill="x",
        padx=8,
        pady=6
    )

    # ======================================
    # GAMBAR BAHAN
    # ======================================

    path_gambar = cari_gambar_bahan(item)

    if path_gambar:

        try:
            img = Image.open(path_gambar).convert("RGB")

            img.thumbnail(
                (100, 100),
                Image.Resampling.LANCZOS
            )

            foto = ImageTk.PhotoImage(img)

            gambar_belanja.append(foto)

            tk.Label(
                kartu,
                image=foto,
                bg="white",
                width=100,
                height=100
            ).pack(
                side="left",
                padx=(0, 15)
            )

        except Exception as error:

            print("Gagal memuat gambar:", error)

            tk.Label(
                kartu,
                text="Gambar tidak dapat dibuka",
                bg="#F0F0E8",
                fg="#888888",
                width=18,
                height=5
            ).pack(
                side="left",
                padx=(0, 15)
            )

    else:

        tk.Label(
            kartu,
            text="Gambar belum tersedia",
            bg="#F0F0E8",
            fg="#888888",
            width=18,
            height=5
        ).pack(
            side="left",
            padx=(0, 15)
        )

    # ======================================
    # INFORMASI BAHAN
    # ======================================

    info = tk.Frame(
        kartu,
        bg="white"
    )

    info.pack(
        side="left",
        fill="both",
        expand=True
    )

    tk.Label(
        info,
        text=item,
        font=("Arial", 12, "bold"),
        fg="#333333",
        bg="white",
        anchor="w"
    ).pack(
        anchor="w",
        pady=(12, 5)
    )

    tk.Label(
        info,
        text="Perlu dibeli",
        font=("Arial", 9),
        fg="#66805A",
        bg="white",
        anchor="w"
    ).pack(anchor="w")

    # ======================================
    # TOMBOL HAPUS
    # ======================================

    tk.Button(
        kartu,
        text="Hapus",
        command=lambda: hapus_belanja(item),
        bg="#F2E5E5",
        fg="#A33B3B",
        activebackground="#E8D0D0",
        relief="flat",
        padx=12,
        pady=6,
        cursor="hand2"
    ).pack(
        side="right",
        padx=5
    )


# ==========================================
# REFRESH DAFTAR BELANJA
# ==========================================

def refresh_belanja():

    global gambar_belanja

    if area_kartu is None:
        return

    for widget in area_kartu.winfo_children():
        widget.destroy()

    gambar_belanja = []

    if not daftar_belanja:

        tk.Label(
            area_kartu,
            text="Belum ada bahan yang perlu dibeli.",
            font=("Arial", 11),
            fg="#888888",
            bg="#FFFEFA",
            pady=30
        ).pack(fill="x")

        return

    for item in daftar_belanja:
        buat_kartu(area_kartu, item)


# ==========================================
# MEMBUAT HALAMAN DAFTAR BELANJA
# ==========================================

def buat_tab(parent):

    global area_kartu

    halaman = tk.Frame(
        parent,
        bg="#F5F3E9"
    )

    halaman.pack(
        fill="both",
        expand=True
    )

    konten = tk.Frame(
        halaman,
        bg="#FFFEFA",
        padx=25,
        pady=20
    )

    konten.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=25
    )

    # JUDUL
    tk.Label(
        konten,
        text="Daftar Belanja",
        font=("Arial", 20, "bold"),
        fg="#333333",
        bg="#FFFEFA"
    ).pack(anchor="w")

    tk.Label(
        konten,
        text="Catat bahan yang perlu dibeli",
        font=("Arial", 10),
        fg="#888888",
        bg="#FFFEFA"
    ).pack(
        anchor="w",
        pady=(2, 15)
    )

    # AREA SCROLL
    wadah = tk.Frame(
        konten,
        bg="#FFFEFA"
    )

    wadah.pack(
        fill="both",
        expand=True
    )

    canvas = tk.Canvas(
        wadah,
        bg="#FFFEFA",
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        wadah,
        orient="vertical",
        command=canvas.yview
    )

    area_kartu = tk.Frame(
        canvas,
        bg="#FFFEFA"
    )

    window_id = canvas.create_window(
        (0, 0),
        window=area_kartu,
        anchor="nw"
    )

    area_kartu.bind(
        "<Configure>",
        lambda event: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.bind(
        "<Configure>",
        lambda event: canvas.itemconfigure(
            window_id,
            width=event.width
        )
    )

    canvas.configure(
        yscrollcommand=scrollbar.set
    )

    canvas.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    refresh_belanja()

    return halaman
