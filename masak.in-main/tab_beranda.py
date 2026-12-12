
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
import re

from data_resep import RESEP
from detail_resep import buka_detail


hasil_cari = []
gambar_resep = {}


def normalisasi(teks):
    """
    Menghapus ekstensi gambar berulang,
    spasi, tanda baca, dan simbol.
    """

    teks = teks.lower().strip()

    # Menghapus ekstensi .png, .jpg, .jpeg berulang
    while True:
        nama_baru, ekstensi = os.path.splitext(teks)

        if ekstensi.lower() in [".png", ".jpg", ".jpeg"]:
            teks = nama_baru
        else:
            break

    return re.sub(r"[^a-z0-9]", "", teks)


def buat_tab(parent, root):

    global hasil_cari, gambar_resep

    hasil_cari = []
    gambar_resep = {}

    # =====================================
    # FOLDER GAMBAR
    # =====================================

    folder_gambar = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "gambar"
    )

    print("Folder gambar:", folder_gambar)

    if not os.path.isdir(folder_gambar):
        messagebox.showerror(
            "Folder tidak ditemukan",
            f"Folder gambar tidak ditemukan:\n{folder_gambar}"
        )

    # =====================================
    # JUDUL HALAMAN
    # =====================================

    tk.Label(
        parent,
        text="Cari nama masakan",
        font=("Arial", 12, "bold")
    ).pack(anchor="w")

    baris_cari = tk.Frame(parent)
    baris_cari.pack(fill="x", pady=8)

    pencarian = tk.StringVar()

    input_cari = tk.Entry(
        baris_cari,
        textvariable=pencarian,
        font=("Arial", 11)
    )

    input_cari.pack(
        side="left",
        fill="x",
        expand=True,
        ipady=5
    )

    # =====================================
    # MEMBACA GAMBAR MASAKAN
    # =====================================

    def ambil_gambar(nama_masakan):

        if not os.path.isdir(folder_gambar):
            return None

        target = normalisasi(nama_masakan)

        for nama_file in os.listdir(folder_gambar):

            nama_dasar = os.path.splitext(nama_file)[0]

            ekstensi = os.path.splitext(nama_file)[1].lower()

            if ekstensi not in [".png", ".jpg", ".jpeg"]:
                continue

            nama_file_normal = normalisasi(nama_dasar)

            if nama_file_normal == target:

                lokasi = os.path.join(
                    folder_gambar,
                    nama_file
                )

                try:
                    with Image.open(lokasi) as img:

                        img = img.convert("RGB")
                        img.thumbnail((100, 70))

                        foto = ImageTk.PhotoImage(img.copy())

                    # Simpan gambar agar tidak hilang
                    gambar_resep[nama_masakan] = foto

                    print(
                        f"Foto berhasil dimuat: {nama_file}"
                    )

                    return foto

                except Exception as error:

                    print(
                        f"Gagal membaca {nama_file}: {error}"
                    )

                    return None

        print(
            f"Foto tidak ditemukan untuk: {nama_masakan}"
        )

        return None

    # =====================================
    # TABEL DAFTAR RESEP
    # =====================================

    style = ttk.Style()

    style.configure(
        "Treeview",
        rowheight=85,
        font=("Arial", 10)
    )

    style.configure(
        "Treeview.Heading",
        font=("Arial", 10, "bold")
    )

    tabel = ttk.Treeview(
        parent,
        columns=("nama", "waktu", "porsi"),
        show="tree headings",
        height=12
    )

    tabel.heading(
        "#0",
        text="Foto"
    )

    tabel.heading(
        "nama",
        text="Nama Masakan"
    )

    tabel.heading(
        "waktu",
        text="Waktu"
    )

    tabel.heading(
        "porsi",
        text="Porsi"
    )

    tabel.column(
        "#0",
        width=130,
        minwidth=100,
        anchor="center"
    )

    tabel.column(
        "nama",
        width=350,
        anchor="w"
    )

    tabel.column(
        "waktu",
        width=120,
        anchor="center"
    )

    tabel.column(
        "porsi",
        width=120,
        anchor="center"
    )

    tabel.pack(
        fill="both",
        expand=True,
        pady=8
    )

    # =====================================
    # FUNGSI PENCARIAN RESEP
    # =====================================

    def cari_resep():

        kata = pencarian.get().strip().lower()

        hasil_cari.clear()

        tabel.delete(
            *tabel.get_children()
        )

        kata_daftar = kata.split()

        for resep in RESEP:

            nama = resep["nama"]

            bahan = " ".join(resep["bahan"])

            teks = (
                nama.lower()
                + " "
                + bahan.lower()
            )

            if all(
                item in teks
                for item in kata_daftar
            ):

                hasil_cari.append(resep)

                # Membaca foto sesuai nama masakan
                foto = ambil_gambar(nama)

                indeks = len(hasil_cari) - 1

                tabel.insert(
                    "",
                    "end",
                    iid=str(indeks),
                    text="",
                    image=foto if foto else "",
                    values=(
                        nama,
                        resep["waktu"],
                        resep["porsi"]
                    )
                )

        if not hasil_cari:

            messagebox.showinfo(
                "Hasil pencarian",
                "Tidak ada resep yang cocok."
            )

    # =====================================
    # TOMBOL CARI
    # =====================================

    tombol_cari = tk.Button(
        baris_cari,
        text="Cari",
        command=cari_resep,
        bg="#66805A",
        fg="white",
        activebackground="#536B49",
        activeforeground="white",
        relief="flat",
        padx=18,
        pady=5,
        font=("Arial", 10)
    )

    tombol_cari.pack(
        side="left",
        padx=(8, 0)
    )

    input_cari.bind(
        "<Return>",
        lambda event: cari_resep()
    )

    # =====================================
    # MEMBUKA DETAIL RESEP
    # =====================================

    def pilih_resep(event=None):

        pilihan = tabel.selection()

        if not pilihan:
            return

        indeks = int(pilihan[0])

        resep = hasil_cari[indeks]

        buka_detail(
            root,
            resep
        )

    tabel.bind(
        "<Double-1>",
        pilih_resep
    )

    # =====================================
    # KETERANGAN
    # =====================================

    tk.Label(
        parent,
        text=(
            "Ketik nama resep atau bahan, tekan Cari, "
            "lalu klik dua kali hasilnya."
        ),
        font=("Arial", 9)
    ).pack(anchor="w")

    # =====================================
    # TAMPILKAN SEMUA RESEP
    # =====================================

    cari_resep()

    return parent
