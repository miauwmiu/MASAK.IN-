"""
Halaman utama Masak.in (setelah login).
Tampilan: sidebar + kartu di atas background bergambar.
Isi tiap fitur tetap memakai fungsi buat_tab milik temanmu.
"""

from pathlib import Path
from tkinter import ttk

import customtkinter as ctk
from PIL import Image, ImageOps

from tab_beranda import buat_tab as buat_tab_beranda
from tab_punya import buat_tab as buat_tab_punya
from tab_favorit import buat_tab as buat_tab_favorit
from tab_belanja import buat_tab as buat_tab_belanja


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

FOLDER_GAMBAR = Path(__file__).parent / "gambar"

# Warna
KREM = "#F8F4EA"
PUTIH = "#FFFDF8"
SIDEBAR = "#FDFBF5"
HIJAU = "#687653"
HIJAU_TUA = "#465237"
ABU = "#88847C"
GARIS = "#DDD8CC"
SOFT = "#EAE6DA"
TEKS = "#332D25"

# Ukuran dasar desain
LEBAR, TINGGI = 1180, 680
SIDEBAR_W = 220
ISI_W = LEBAR - SIDEBAR_W - 1


def siapkan_bg(nama, ukuran, dekorasi=()):
    """Muat background lalu tempelkan hiasan PNG transparan."""
    path = FOLDER_GAMBAR / nama

    if path.exists():
        img = Image.open(path).convert("RGB")

        if img.width >= 1200:
            # File desain memiliki panel sidebar 240 px di sebelah kiri.
            img = img.crop((240, 0, img.width, img.height))

        img = ImageOps.fit(img, ukuran, Image.LANCZOS)
    else:
        img = Image.new("RGB", ukuran, (248, 244, 234))

    for file, (x, y), skala in dekorasi:
        path_dekorasi = FOLDER_GAMBAR / file

        if path_dekorasi.exists():
            dekorasi_img = Image.open(path_dekorasi).convert("RGBA")
            ukuran_baru = (
                int(dekorasi_img.width * skala),
                int(dekorasi_img.height * skala),
            )
            dekorasi_img = dekorasi_img.resize(ukuran_baru, Image.LANCZOS)
            img.paste(dekorasi_img, (x, y), dekorasi_img)

    return ctk.CTkImage(
        light_image=img,
        dark_image=img,
        size=ukuran,
    )


def gaya_ttk():
    """Mengatur tampilan widget ttk agar sesuai dengan tema aplikasi."""
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        ".",
        background=PUTIH,
        foreground=TEKS,
        font=("Arial", 11),
    )
    style.configure("TFrame", background=PUTIH)
    style.configure("TLabel", background=PUTIH, foreground=TEKS)
    style.configure("TCheckbutton", background=PUTIH)

    style.configure(
        "TButton",
        background=HIJAU,
        foreground="white",
        borderwidth=0,
        padding=(14, 6),
        font=("Arial", 11, "bold"),
    )
    style.map("TButton", background=[("active", HIJAU_TUA)])

    style.configure(
        "TEntry",
        fieldbackground="white",
        bordercolor=GARIS,
        padding=6,
    )

    style.configure(
        "Treeview",
        background="white",
        fieldbackground="white",
        rowheight=32,
        bordercolor=GARIS,
        font=("Arial", 11),
    )
    style.configure(
        "Treeview.Heading",
        background=SOFT,
        foreground=HIJAU_TUA,
        font=("Arial", 11, "bold"),
        relief="flat",
        padding=6,
    )
    style.map(
        "Treeview",
        background=[("selected", "#DCE4CC")],
        foreground=[("selected", TEKS)],
    )


class Halaman(ctk.CTkFrame):
    """Satu halaman fitur: background, hiasan, kartu, dan isi fitur."""

    def __init__(self, master, judul, subjudul, bg, dekorasi, isi_fn):
        super().__init__(
            master,
            fg_color=KREM,
            corner_radius=0,
        )

        self.gambar = siapkan_bg(bg, (ISI_W, TINGGI), dekorasi)

        ctk.CTkLabel(
            self,
            text="",
            image=self.gambar,
        ).place(x=0, y=0)

        kartu = ctk.CTkFrame(
            self,
            fg_color=PUTIH,
            corner_radius=28,
            border_width=1,
            border_color=GARIS,
        )
        kartu.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            relwidth=0.88,
            relheight=0.88,
        )

        ctk.CTkLabel(
            kartu,
            text=judul,
            font=("Arial", 24, "bold"),
            text_color=TEKS,
        ).pack(anchor="w", padx=30, pady=(24, 0))

        ctk.CTkLabel(
            kartu,
            text=subjudul,
            font=("Arial", 13),
            text_color=ABU,
        ).pack(anchor="w", padx=30, pady=(0, 8))

        isi = ttk.Frame(kartu, padding=(10, 4, 10, 10))
        isi.pack(fill="both", expand=True, padx=20, pady=(0, 18))

        try:
            isi_fn(isi)
        except Exception as error:
            import traceback
            traceback.print_exc()

            ttk.Label(
                isi,
                text=f"Fitur ini error:\n{type(error).__name__}: {error}",
                foreground="#B00020",
                wraplength=600,
            ).pack(anchor="w", pady=10)


class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Masak.in")
        self.geometry("1120x720")
        self.minsize(1000, 650)
        self.minsize(1000, 650)
        self.resizable(True, True)
        self.configure(fg_color=KREM)

        # Menyamakan ukuran font widget Tk biasa.
        self.tk.call("tk", "scaling", 96 / 72)

        gaya_ttk()

        # ----- Sidebar -----
        sidebar = ctk.CTkFrame(
            self,
            width=SIDEBAR_W,
            fg_color=SIDEBAR,
            corner_radius=0,
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        ctk.CTkFrame(
            self,
            width=1,
            fg_color=GARIS,
            corner_radius=0,
        ).pack(side="left", fill="y")

        logo_path = FOLDER_GAMBAR / "logo.png"

        if logo_path.exists():
            logo = Image.open(logo_path)
            self.logo = ctk.CTkImage(
                light_image=logo,
                dark_image=logo,
                size=(180, 66),
            )
            ctk.CTkLabel(
                sidebar,
                text="",
                image=self.logo,
            ).pack(pady=(26, 22))
        else:
            ctk.CTkLabel(
                sidebar,
                text="Masak.in",
                font=("Arial", 26, "bold"),
                text_color=HIJAU,
            ).pack(pady=(30, 24))

        menu = [
            ("cari", "Cari Resep"),
            ("bahan", "Bahan di Rumah"),
            ("favorit", "Favorit"),
            ("belanja", "Daftar Belanja"),
        ]

        self.tombol = {}

        for kunci, teks in menu:
            tombol = ctk.CTkButton(
                sidebar,
                text=teks,
                anchor="w",
                height=44,
                corner_radius=22,
                fg_color="transparent",
                hover_color=SOFT,
                text_color=HIJAU_TUA,
                font=("Arial", 14),
                command=lambda k=kunci: self.tampilkan(k),
            )
            tombol.pack(fill="x", padx=18, pady=3)
            self.tombol[kunci] = tombol

        ctk.CTkButton(
            sidebar,
            text="Keluar",
            height=40,
            corner_radius=20,
            fg_color=SOFT,
            hover_color="#DCD8CA",
            text_color=HIJAU_TUA,
            font=("Arial", 13),
            command=self.destroy,
        ).pack(side="bottom", fill="x", padx=18, pady=22)

        # ----- Area isi -----
        area = ctk.CTkFrame(
            self,
            fg_color=KREM,
            corner_radius=0,
        )
        area.pack(side="left", fill="both", expand=True)

        # (judul, subjudul, file background, dekorasi, fungsi isi)
        daftar = {
            "cari": (
                "Cari Resep",
                "Temukan resep sesuai selera dan bahan yang kamu punya",
                "bg_cari resep.png",
                [
                    ("deco_menjalar.png", (790, -30), 0.55),
                    ("deco_daun.png", (10, 570), 0.6),
                    ("deco_kilau.png", (20, 8), 0.3),
                ],
                lambda frame: buat_tab_beranda(frame, self),
            ),
            "bahan": (
                "Bahan di Rumah",
                "Catat bahan yang kamu punya, lihat resep yang cocok",
                "bg_bahan dirumah.png",
                [
                    ("deco_ranting.png", (800, 290), 0.6),
                    ("deco_percik.png", (860, 6), 0.5),
                ],
                lambda frame: buat_tab_punya(frame, self),
            ),
            "favorit": (
                "Favorit",
                "Resep yang kamu simpan",
                "bg_favorit.png",
                [
                    ("deco_menjalar.png", (790, -30), 0.55),
                    ("deco_pot_tanaman.png", (20, 500), 0.4),
                ],
                lambda frame: buat_tab_favorit(frame, self),
            ),
            "belanja": (
                "Daftar Belanja",
                "Catat bahan yang perlu dibeli",
                "bg_belanja.png",
                [
                    ("deco_pot_tanaman.png", (700, 420), 0.55),
                    ("deco_daun.png", (10, 560), 0.6),
                    ("deco_percik.png", (860, 6), 0.5),
                ],
                lambda frame: buat_tab_belanja(frame),
            ),
        }

        self.halaman = {}

        for kunci, (judul, subjudul, bg, dekorasi, isi_fn) in daftar.items():
            print(f"Membuat halaman '{kunci}'...", flush=True)

            halaman = Halaman(
                area,
                judul,
                subjudul,
                bg,
                dekorasi,
                isi_fn,
            )
            halaman.place(x=0, y=0, relwidth=1, relheight=1)
            self.halaman[kunci] = halaman

        self.tampilkan("cari")
        print("Semua halaman utama siap.", flush=True)

   
    def tampilkan(self, kunci):
        self.halaman[kunci].tkraise()

        for nama, tombol in self.tombol.items():
            aktif = nama == kunci
            tombol.configure(
                fg_color=HIJAU if aktif else "transparent",
                text_color="white" if aktif else HIJAU_TUA,
                hover_color=HIJAU if aktif else SOFT,
            )


if __name__ == "__main__":
    app = MainApp()
    app.mainloop()
