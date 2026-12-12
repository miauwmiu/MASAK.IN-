
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import re

from data_resep import RESEP
from simpan_data import muat, simpan


# ==========================================
# PENGATURAN
# ==========================================

folder_gambar = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "gambar"
)

nama_tersimpan = muat("favorit")

favorit = [
    resep for resep in RESEP
    if resep["nama"] in nama_tersimpan
]

gambar_favorit = []
pilihan_favorit = None
area_kartu = None
root_aplikasi = None
frame_kartu = None


# ==========================================
# PENCARIAN GAMBAR
# ==========================================

def normalisasi(nama):
    nama = nama.lower().strip()
    nama = re.sub(r"\s+", " ", nama)

    while True:
        nama_baru = re.sub(
            r"\.(png|jpg|jpeg)$",
            "",
            nama
        )

        if nama_baru == nama:
            break

        nama = nama_baru

    return nama


def cari_gambar(nama_resep):
    if not os.path.exists(folder_gambar):
        return None

    target = normalisasi(nama_resep)

    for file in os.listdir(folder_gambar):
        nama_file = normalisasi(file)

        if nama_file == target:
            return os.path.join(folder_gambar, file)

    return None


# ==========================================
# SIMPAN FAVORIT
# ==========================================

def simpan_favorit(resep):
    if resep["nama"] not in [
        item["nama"] for item in favorit
    ]:
        favorit.append(resep)

        simpan(
            "favorit",
            [item["nama"] for item in favorit]
        )

        refresh_favorit()


# ==========================================
# HAPUS FAVORIT
# ==========================================

def hapus_favorit(resep):
    global pilihan_favorit

    if not messagebox.askyesno(
        "Hapus Favorit",
        f"Hapus {resep['nama']} dari favorit?"
    ):
        return

    favorit[:] = [
        item for item in favorit
        if item["nama"] != resep["nama"]
    ]

    simpan(
        "favorit",
        [item["nama"] for item in favorit]
    )

    pilihan_favorit = None
    refresh_favorit()


# ==========================================
# BUKA DETAIL RESEP
# ==========================================

def buka_resep(resep):
    from detail_resep import buka_detail

    buka_detail(root_aplikasi, resep)


# ==========================================
# PILIH RESEP
# ==========================================

def pilih_resep(resep):
    global pilihan_favorit

    pilihan_favorit = resep


# ==========================================
# MEMBUAT KARTU RESEP
# ==========================================

def buat_kartu(parent, resep):
    global gambar_favorit

    kartu = tk.Frame(
        parent,
        bg="white",
        bd=1,
        relief="solid",
        padx=12,
        pady=12
    )

    kartu.pack(
        fill="x",
        padx=12,
        pady=8
    )

    isi = tk.Frame(
        kartu,
        bg="white"
    )

    isi.pack(
        fill="x"
    )

    # GAMBAR RESEP
    path_gambar = cari_gambar(resep["nama"])

    if path_gambar:
        try:
            gambar = Image.open(path_gambar)
            gambar = gambar.resize((120, 100))

            foto = ImageTk.PhotoImage(gambar)

            gambar_favorit.append(foto)

            label_gambar = tk.Label(
                isi,
                image=foto,
                bg="white"
            )

            label_gambar.pack(
                side="left",
                padx=(0, 15)
            )

        except Exception as error:
            print("Gagal memuat gambar:", error)

    # BAGIAN INFORMASI
    info = tk.Frame(
        isi,
        bg="white"
    )

    info.pack(
        side="left",
        fill="both",
        expand=True
    )

    label_nama = tk.Label(
        info,
        text=resep["nama"],
        font=("Arial", 13, "bold"),
        fg="#285943",
        bg="white",
        anchor="w"
    )

    label_nama.pack(
        anchor="w",
        pady=(5, 8)
    )

    waktu = resep.get("waktu", "-")

    label_waktu = tk.Label(
        info,
        text=f"Waktu memasak: {waktu}",
        font=("Arial", 10),
        fg="#555555",
        bg="white",
        anchor="w"
    )

    label_waktu.pack(
        anchor="w",
        pady=3
    )

    # TOMBOL
    tombol = tk.Frame(
        isi,
        bg="white"
    )

    tombol.pack(
        side="right",
        padx=5
    )

    tombol_detail = tk.Button(
        tombol,
        text="Lihat Resep",
        bg="#397B57",
        fg="white",
        activebackground="#285943",
        activeforeground="white",
        relief="flat",
        padx=12,
        pady=6,
        cursor="hand2",
        command=lambda r=resep: buka_resep(r)
    )

    tombol_detail.pack(
        pady=5
    )

    tombol_hapus = tk.Button(
        tombol,
        text="Hapus",
        bg="#F2E5E5",
        fg="#A33B3B",
        activebackground="#E8D0D0",
        relief="flat",
        padx=12,
        pady=6,
        cursor="hand2",
        command=lambda r=resep: hapus_favorit(r)
    )

    tombol_hapus.pack(
        pady=5
    )

    # KARTU BISA DIKLIK UNTUK DIPILIH
    for widget in (kartu, isi, info, label_nama, label_waktu):
        widget.bind(
            "<Button-1>",
            lambda event, r=resep: pilih_resep(r)
        )


# ==========================================
# REFRESH DAFTAR FAVORIT
# ==========================================

def refresh_favorit():
    global gambar_favorit

    if area_kartu is None:
        return

    for widget in area_kartu.winfo_children():
        widget.destroy()

    gambar_favorit = []

    if not favorit:
        label_kosong = tk.Label(
            area_kartu,
            text="Belum ada resep favorit.",
            font=("Arial", 12),
            fg="#777777",
            bg="white",
            pady=30
        )

        label_kosong.pack(
            fill="x"
        )

        return

    for resep in favorit:
        buat_kartu(area_kartu, resep)


# ==========================================
# MEMBUAT TAB FAVORIT
# ==========================================

def buat_tab(parent, root):
    global area_kartu
    global root_aplikasi

    root_aplikasi = root

    # FRAME UTAMA
    halaman = tk.Frame(
        parent,
        bg="#F5F7F5"
    )

    halaman.pack(
        fill="both",
        expand=True
    )

    # JUDUL
    judul = tk.Label(
        halaman,
        text="Resep Favorit",
        font=("Arial", 20, "bold"),
        fg="#285943",
        bg="#F5F7F5"
    )

    judul.pack(
        anchor="w",
        padx=20,
        pady=(20, 5)
    )

    deskripsi = tk.Label(
        halaman,
        text="Kumpulan resep yang kamu simpan.",
        font=("Arial", 10),
        fg="#666666",
        bg="#F5F7F5"
    )

    deskripsi.pack(
        anchor="w",
        padx=20,
        pady=(0, 15)
    )

    # AREA SCROLL
    wadah = tk.Frame(
        halaman,
        bg="#F5F7F5"
    )

    wadah.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=5
    )

    canvas = tk.Canvas(
        wadah,
        bg="#F5F7F5",
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        wadah,
        orient="vertical",
        command=canvas.yview
    )

    area_kartu = tk.Frame(
        canvas,
        bg="#F5F7F5"
    )

    area_kartu.bind(
        "<Configure>",
        lambda event: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.create_window(
        (0, 0),
        window=area_kartu,
        anchor="nw",
        width=canvas.winfo_width()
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

    def sesuaikan_lebar(event):
        canvas.itemconfigure(
            1,
            width=event.width
        )

    canvas.bind(
        "<Configure>",
        sesuaikan_lebar
    )

    refresh_favorit()

    return halaman
