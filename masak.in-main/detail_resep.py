import tkinter as tk
from tkinter import messagebox

import tab_belanja
import tab_favorit


def buka_detail(root, resep):
    jendela = tk.Toplevel(root)
    jendela.title(resep["nama"])
    jendela.geometry("560x530")
    jendela.transient(root)

    tk.Label(
        jendela,
        text=resep["nama"],
        font=("Arial", 16, "bold"),
        fg="#66805A",
    ).pack(anchor="w", padx=16, pady=(14, 4))

    tk.Label(
        jendela,
        text=f"{resep['waktu']}  |  {resep['porsi']}",
    ).pack(anchor="w", padx=16)

    tk.Label(
        jendela,
        text="Bahan:",
        font=("Arial", 11, "bold"),
    ).pack(anchor="w", padx=16, pady=(12, 4))

    for bahan in resep["bahan"]:
        tk.Label(
            jendela,
            text="- " + bahan,
        ).pack(anchor="w", padx=28)

    def tambah_belanja():
        tab_belanja.tambah_belanja(resep["bahan"])
        messagebox.showinfo(
            "Daftar belanja",
            "Bahan berhasil ditambahkan.",
            parent=jendela,
        )

    def simpan_favorit():
        tab_favorit.simpan_favorit(resep)
        messagebox.showinfo(
            "Favorit",
            "Resep disimpan ke favorit.",
            parent=jendela,
        )

    tombol = tk.Frame(jendela)
    tombol.pack(fill="x", padx=16, pady=12)

    tk.Button(
        tombol,
        text="Tambah ke Daftar Belanja",
        command=tambah_belanja,
        bg="#66805A",
        fg="white",
        relief="flat",
        padx=10,
        pady=5,
    ).pack(side="left")

    tk.Button(
        tombol,
        text="Simpan ke Favorit",
        command=simpan_favorit,
        bg="#EAF0E5",
        relief="flat",
        padx=10,
        pady=5,
    ).pack(side="left", padx=8)

    tk.Label(
        jendela,
        text="Cara membuat:",
        font=("Arial", 11, "bold"),
    ).pack(anchor="w", padx=16, pady=(8, 4))

    teks_cara = tk.Text(
        jendela,
        height=10,
        wrap="word",
    )
    teks_cara.pack(fill="both", expand=True, padx=16, pady=(0, 16))

    teks_cara.insert(
        "1.0",
        "\n".join(
            f"{nomor}. {cara}"
            for nomor, cara in enumerate(resep["cara"], start=1)
        ),
    )
    teks_cara.config(state="disabled")