
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
import re

from data_resep import RESEP, PILIHAN_BAHAN, BATAS_BAHAN_DIMILIKI


# ==================================================
# PENGATURAN
# ==================================================

folder_gambar = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "gambar"
)

pilihan_vars = {}
gambar_bahan = []
gambar_resep = []

area_hasil = None
resep_cocok = []


# ==================================================
# ALIAS NAMA BAHAN DAN GAMBAR
# ==================================================

ALIAS_GAMBAR = {
    "kol": ["kol", "kubis"],
    "kubis": ["kubis", "kol"],
    "bayam": ["bayam", "bayam 1"],
    "jagung": ["jagung", "jagung manis"],
    "cabai": ["cabai", "cabai merah"],
    "kangkung": ["kangkung"],
    "wortel": ["wortel"],
    "sawi": ["sawi"],
    "buncis": ["buncis"],
    "tomat": ["tomat"],
    "terong": ["terong"],
    "kentang": ["kentang"],
    "tauge": ["tauge"],
    "telur": ["telur"],
    "ayam": ["ayam"],
    "tempe": ["tempe"],
    "tahu": ["tahu"],
    "bawang merah": ["bawang merah"],
    "bawang putih": ["bawang putih"],
    "daun bawang": ["daun bawang"],
    "seledri": ["seledri"]
}


# ==================================================
# NORMALISASI NAMA
# ==================================================

def normalisasi(teks):
    teks = os.path.basename(str(teks)).lower().strip()

    # Menghilangkan ekstensi berulang, misalnya:
    # bayam 1.png.jpeg menjadi bayam 1

    while True:
        nama, ekstensi = os.path.splitext(teks)

        if ekstensi.lower() in (
            ".png", ".jpg", ".jpeg",
            ".webp", ".bmp"
        ):
            teks = nama
        else:
            break

    teks = re.sub(r"[^a-z0-9]", "", teks)

    return teks


# ==================================================
# MENCARI GAMBAR
# ==================================================

def cari_gambar(nama):

    if not os.path.isdir(folder_gambar):
        print("Folder gambar tidak ditemukan:", folder_gambar)
        return None

    target = normalisasi(nama)

    kandidat = ALIAS_GAMBAR.get(
        str(nama).lower().strip(),
        [str(nama)]
    )

    kandidat_normal = [
        normalisasi(item)
        for item in kandidat
    ]

    ekstensi = (
        ".png", ".jpg", ".jpeg",
        ".webp", ".bmp"
    )

    daftar_file = sorted(os.listdir(folder_gambar))

    # Prioritaskan kecocokan nama yang tepat.
    for file in daftar_file:

        if not file.lower().endswith(ekstensi):
            continue

        if normalisasi(file) in kandidat_normal:
            return os.path.join(folder_gambar, file)

    # Mendukung nama tambahan seperti bayam 1.
    for file in daftar_file:

        if not file.lower().endswith(ekstensi):
            continue

        nama_file = normalisasi(file)

        for kandidat_nama in kandidat_normal:
            if nama_file.startswith(kandidat_nama):
                return os.path.join(folder_gambar, file)

    return None


# ==================================================
# MEMBUAT FOTO
# ==================================================

def buat_foto(path, ukuran):

    if not path:
        return None

    try:
        img = Image.open(path).convert("RGB")
        img.thumbnail(ukuran, Image.Resampling.LANCZOS)

        return ImageTk.PhotoImage(img)

    except Exception as error:
        print("Gagal membuka gambar:", path, error)
        return None


# ==================================================
# MENGENALI BAHAN DALAM RESEP
# ==================================================

def kunci_bahan(teks_bahan):

    teks = normalisasi(teks_bahan)

    # Periksa nama bahan terpanjang terlebih dahulu
    semua_bahan = sorted(
        ALIAS_GAMBAR.keys(),
        key=len,
        reverse=True
    )

    for bahan in semua_bahan:

        daftar_alias = ALIAS_GAMBAR[bahan]

        for alias in daftar_alias + [bahan]:

            if normalisasi(alias) in teks:
                return bahan

    for bahan in PILIHAN_BAHAN:

        if normalisasi(bahan) in teks:
            return bahan

    return None


# ==================================================
# HALAMAN BAHAN DI RUMAH
# ==================================================

def buat_tab(parent, root):

    global area_hasil

    pilihan_vars.clear()
    gambar_bahan.clear()
    gambar_resep.clear()
    resep_cocok.clear()

    # Jangan membuat judul Bahan di Rumah lagi.
    # Judul halaman sudah dibuat oleh halaman utama.

    # ==================================================
    # SUBJUDUL
    # ==================================================

    tk.Label(
        parent,
        text="Pilih Bahan yang Kamu Punya",
        font=("Arial", 15, "bold"),
        bg="#FFFEFA",
        fg="#333333"
    ).pack(
        anchor="w",
        padx=20,
        pady=(12, 3)
    )

    tk.Label(
        parent,
        text=f"Pilih maksimal {BATAS_BAHAN_DIMILIKI} jenis bahan makanan.",
        font=("Arial", 9),
        bg="#FFFEFA",
        fg="#666666"
    ).pack(
        anchor="w",
        padx=20
    )

    tk.Label(
        parent,
        text="Tersedia sayuran, protein, dan bumbu.",
        font=("Arial", 9),
        bg="#FFFEFA",
        fg="#666666"
    ).pack(
        anchor="w",
        padx=20,
        pady=(2, 8)
    )

    # ==================================================
    # AREA PILIHAN BAHAN
    # ==================================================

    area_luar = tk.Frame(
        parent,
        bg="#FFFEFA"
    )

    area_luar.pack(
        fill="x",
        padx=20,
        pady=5
    )

    canvas_bahan = tk.Canvas(
        area_luar,
        height=205,
        bg="#FFFEFA",
        highlightthickness=0
    )

    scrollbar_bahan = ttk.Scrollbar(
        area_luar,
        orient="vertical",
        command=canvas_bahan.yview
    )

    frame_bahan = tk.Frame(
        canvas_bahan,
        bg="#FFFEFA"
    )

    window_bahan = canvas_bahan.create_window(
        (0, 0),
        window=frame_bahan,
        anchor="nw"
    )

    frame_bahan.bind(
        "<Configure>",
        lambda event: canvas_bahan.configure(
            scrollregion=canvas_bahan.bbox("all")
        )
    )

    canvas_bahan.bind(
        "<Configure>",
        lambda event: canvas_bahan.itemconfigure(
            window_bahan,
            width=event.width
        )
    )

    canvas_bahan.configure(
        yscrollcommand=scrollbar_bahan.set
    )

    canvas_bahan.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar_bahan.pack(
        side="right",
        fill="y"
    )

    # ==================================================
    # KARTU BAHAN
    # ==================================================

    for i, bahan in enumerate(PILIHAN_BAHAN):

        var = tk.BooleanVar(value=False)
        pilihan_vars[bahan] = var

        kartu = tk.Frame(
            frame_bahan,
            bg="white",
            bd=1,
            relief="solid",
            width=145,
            height=125
        )

        kartu.grid(
            row=i // 3,
            column=i % 3,
            padx=5,
            pady=5,
            sticky="nsew"
        )

        kartu.grid_propagate(False)

        path = cari_gambar(bahan)
        foto = buat_foto(path, (85, 75))

        if foto:

            gambar_bahan.append(foto)

            tk.Label(
                kartu,
                image=foto,
                bg="white"
            ).pack(pady=(5, 2))

        else:

            tk.Label(
                kartu,
                text="Foto belum tersedia",
                bg="white",
                fg="#999999",
                font=("Arial", 9)
            ).pack(pady=20)

            print("Gambar bahan tidak ditemukan:", bahan)

        tk.Checkbutton(
            kartu,
            text=bahan.capitalize(),
            variable=var,
            bg="white",
            activebackground="white",
            font=("Arial", 9, "bold")
        ).pack()

    for kolom in range(3):
        frame_bahan.grid_columnconfigure(
            kolom,
            weight=1
        )

    # ==================================================
    # JUMLAH BAHAN DIPILIH
    # ==================================================

    label_jumlah = tk.Label(
        parent,
        text="0 bahan dipilih",
        font=("Arial", 9),
        fg="#777777",
        bg="#FFFEFA"
    )

    label_jumlah.pack(
        anchor="w",
        padx=20,
        pady=(3, 5)
    )

    def perbarui_jumlah():

        jumlah = sum(
            var.get()
            for var in pilihan_vars.values()
        )

        label_jumlah.config(
            text=f"{jumlah} bahan dipilih dari maksimal "
                 f"{BATAS_BAHAN_DIMILIKI}"
        )

        parent.after(300, perbarui_jumlah)

    perbarui_jumlah()

    # ==================================================
    # TOMBOL CARI MASAKAN
    # DILETAKKAN SEBELUM AREA HASIL
    # ==================================================

    def cari_masakan():

        pilihan = {
            bahan
            for bahan, var in pilihan_vars.items()
            if var.get()
        }

        if len(pilihan) > BATAS_BAHAN_DIMILIKI:

            messagebox.showwarning(
                "Batas bahan",
                f"Kamu hanya dapat memilih maksimal "
                f"{BATAS_BAHAN_DIMILIKI} jenis bahan."
            )

            return

        if not pilihan:

            messagebox.showinfo(
                "Pilih bahan",
                "Silakan pilih bahan yang kamu punya terlebih dahulu."
            )

            return

        for widget in area_hasil.winfo_children():
            widget.destroy()

        gambar_resep.clear()
        resep_cocok.clear()

        daftar_hasil = []

        for resep in RESEP:

            ada = []
            kurang = []

            for bahan in resep["bahan"]:

                kunci = kunci_bahan(bahan)

                if kunci and kunci in pilihan:
                    ada.append(bahan)
                else:
                    kurang.append(bahan)

            if ada:
                daftar_hasil.append(
                    (resep, ada, kurang)
                )

        daftar_hasil.sort(
            key=lambda item: (
                len(item[2]),
                -len(item[1])
            )
        )

        if not daftar_hasil:

            tk.Label(
                area_hasil,
                text="Belum ada resep yang cocok dengan bahan pilihanmu.",
                font=("Arial", 10),
                fg="#888888",
                bg="#FFFEFA"
            ).pack(
                anchor="w",
                padx=8,
                pady=20
            )

            return

        tk.Label(
            area_hasil,
            text=f"Ditemukan {len(daftar_hasil)} resep",
            font=("Arial", 10, "bold"),
            fg="#66805A",
            bg="#FFFEFA"
        ).pack(
            anchor="w",
            padx=8,
            pady=5
        )

        for resep, ada, kurang in daftar_hasil:

            resep_cocok.append(resep)

            kartu = tk.Frame(
                area_hasil,
                bg="white",
                bd=1,
                relief="solid",
                padx=12,
                pady=10
            )

            kartu.pack(
                fill="x",
                padx=5,
                pady=6
            )

            # Foto resep dicari berdasarkan nama masakan.
            path = cari_gambar(resep["nama"])

            # Jika foto resep belum tersedia,
            # gunakan foto bahan pertama yang tersedia.
            if not path and ada:
                path = cari_gambar(ada[0])

            foto = buat_foto(path, (115, 100))

            if foto:

                gambar_resep.append(foto)

                tk.Label(
                    kartu,
                    image=foto,
                    bg="white"
                ).pack(
                    side="left",
                    padx=(0, 15)
                )

            else:

                tk.Label(
                    kartu,
                    text="Foto resep\nbelum tersedia",
                    bg="#F0F0E8",
                    fg="#888888",
                    width=15,
                    height=6
                ).pack(
                    side="left",
                    padx=(0, 15)
                )

            informasi = tk.Frame(
                kartu,
                bg="white"
            )

            informasi.pack(
                side="left",
                fill="both",
                expand=True
            )

            tk.Label(
                informasi,
                text=resep["nama"],
                font=("Arial", 12, "bold"),
                fg="#333333",
                bg="white",
                anchor="w"
            ).pack(
                anchor="w",
                pady=(3, 7)
            )

            tk.Label(
                informasi,
                text="Bahan tersedia: " + ", ".join(ada),
                font=("Arial", 9),
                fg="#66805A",
                bg="white",
                anchor="w",
                justify="left",
                wraplength=650
            ).pack(
                anchor="w",
                pady=2
            )

            tk.Label(
                informasi,
                text=(
                    "Bahan kurang: " + ", ".join(kurang)
                    if kurang
                    else "Semua bahan tersedia!"
                ),
                font=("Arial", 9),
                fg="#A66B3F" if kurang else "#66805A",
                bg="white",
                anchor="w",
                justify="left",
                wraplength=650
            ).pack(
                anchor="w",
                pady=2
            )

            def buka_resep(event=None, data_resep=resep):
                from detail_resep import buka_detail
                buka_detail(root, data_resep)

            kartu.bind(
                "<Double-Button-1>",
                buka_resep
            )

            informasi.bind(
                "<Double-Button-1>",
                buka_resep
            )

            for widget in informasi.winfo_children():
                widget.bind(
                    "<Double-Button-1>",
                    buka_resep
                )

    tombol_cari = tk.Button(
        parent,
        text="CARI MASAKAN DARI BAHAN DIPILIH",
        command=cari_masakan,
        font=("Arial", 12, "bold"),
        bg="#66805A",
        fg="white",
        activebackground="#526846",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        pady=12
    )

    tombol_cari.pack(
        fill="x",
        padx=20,
        pady=(5, 10)
    )

    # ==================================================
    # JUDUL HASIL PENCARIAN
    # ==================================================

    tk.Label(
        parent,
        text="Hasil Pencarian Resep",
        font=("Arial", 16, "bold"),
        fg="#333333",
        bg="#FFFEFA"
    ).pack(
        anchor="w",
        padx=20,
        pady=(5, 2)
    )

    tk.Label(
        parent,
        text="Resep yang sesuai dengan bahan yang kamu pilih.",
        font=("Arial", 9),
        fg="#888888",
        bg="#FFFEFA"
    ).pack(
        anchor="w",
        padx=20,
        pady=(0, 5)
    )

    # ==================================================
    # AREA HASIL DENGAN SCROLLBAR
    # ==================================================

    wadah_hasil = tk.Frame(
        parent,
        bg="#FFFEFA"
    )

    wadah_hasil.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=(3, 10)
    )

    canvas_hasil = tk.Canvas(
        wadah_hasil,
        bg="#FFFEFA",
        highlightthickness=0
    )

    scrollbar_hasil = ttk.Scrollbar(
        wadah_hasil,
        orient="vertical",
        command=canvas_hasil.yview
    )

    area_hasil = tk.Frame(
        canvas_hasil,
        bg="#FFFEFA"
    )

    window_hasil = canvas_hasil.create_window(
        (0, 0),
        window=area_hasil,
        anchor="nw"
    )

    area_hasil.bind(
        "<Configure>",
        lambda event: canvas_hasil.configure(
            scrollregion=canvas_hasil.bbox("all")
        )
    )

    canvas_hasil.bind(
        "<Configure>",
        lambda event: canvas_hasil.itemconfigure(
            window_hasil,
            width=event.width
        )
    )

    canvas_hasil.configure(
        yscrollcommand=scrollbar_hasil.set
    )

    canvas_hasil.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar_hasil.pack(
        side="right",
        fill="y"
    )

    return parent
