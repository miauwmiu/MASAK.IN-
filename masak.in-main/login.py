import customtkinter as ctk
from PIL import Image
from pathlib import Path
from tkinter import messagebox

# ==============================
# PENGATURAN APLIKASI
# ==============================

from skala_layar import sesuaikan_skala

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

# Lokasi folder gambar
FOLDER_GAMBAR = Path(__file__).parent / "gambar"

# Warna aplikasi
KREM = "#F8F4EA"
PUTIH = "#FFFDF8"
HIJAU = "#687653"
HIJAU_TUA = "#465237"
ABU = "#88847C"
GARIS = "#DDD8CC"


class LoginApp(ctk.CTk):
    def __init__(self):
        sesuaikan_skala(1120, 720)   # supaya jendela muat di layar
        super().__init__()

        # Penanda untuk main.py: True kalau login sukses
        self.berhasil = False

        self.title("Masak.in - Selamat Datang")
        self.geometry("1120x720")
        self.minsize(1000, 650)
        self.configure(fg_color=KREM)

        # ==============================
        # MEMUAT GAMBAR
        # ==============================

        background = Image.open(FOLDER_GAMBAR / "bg_login.png")
        logo = Image.open(FOLDER_GAMBAR / "logo.png")

        self.gambar_background = ctk.CTkImage(
            light_image=background,
            dark_image=background,
            size=(610, 720)
        )

        self.gambar_logo = ctk.CTkImage(
            light_image=logo,
            dark_image=logo,
            size=(300, 110)
        )

        # ==============================
        # HALAMAN LOGIN
        # ==============================

        halaman_login = ctk.CTkFrame(
            self,
            fg_color=KREM,
            corner_radius=0
        )
        halaman_login.pack(fill="both", expand=True)

        # Bagian kiri: Background dapur
        panel_kiri = ctk.CTkLabel(
            halaman_login,
            text="",
            image=self.gambar_background
        )
        panel_kiri.place(x=0, y=0)

        # Bagian kanan: Kartu login
        kartu_login = ctk.CTkFrame(
            halaman_login,
            width=470,
            height=620,
            corner_radius=30,
            fg_color=PUTIH,
            border_width=1,
            border_color=GARIS
        )
        kartu_login.place(relx=0.73, rely=0.5, anchor="center")
        kartu_login.pack_propagate(False)

        # Logo
        label_logo = ctk.CTkLabel(
            kartu_login,
            text="",
            image=self.gambar_logo
        )
        label_logo.pack(pady=(30, 8))

        # Judul
        ctk.CTkLabel(
            kartu_login,
            text="Selamat Datang!",
            font=("Arial", 25, "bold"),
            text_color="#332D25"
        ).pack(pady=(5, 3))

        ctk.CTkLabel(
            kartu_login,
            text="Masuk untuk mulai memasak dengan lebih mudah",
            font=("Arial", 13),
            text_color=ABU
        ).pack(pady=(0, 28))

        # Input username
        self.entry_username = ctk.CTkEntry(
            kartu_login,
            placeholder_text="Email atau Username",
            width=360,
            height=48,
            corner_radius=24,
            border_color=GARIS,
            fg_color=PUTIH,
            text_color="#332D25",
            font=("Arial", 14)
        )
        self.entry_username.pack(pady=8)

        # Input password
        baris_password = ctk.CTkFrame(
            kartu_login,
            fg_color="transparent"
        )
        baris_password.pack(pady=8)

        self.entry_password = ctk.CTkEntry(
            baris_password,
            placeholder_text="Password",
            show="*",
            width=275,
            height=48,
            corner_radius=24,
            border_color=GARIS,
            fg_color=PUTIH,
            text_color="#332D25",
            font=("Arial", 14)
        )
        self.entry_password.pack(side="left", padx=(0, 5))

        self.tombol_mata = ctk.CTkButton(
            baris_password,
            text="Lihat",
            width=80,
            height=48,
            corner_radius=24,
            fg_color="#EAE6DA",
            hover_color="#DCD8CA",
            text_color=HIJAU_TUA,
            command=self.lihat_password
        )
        self.tombol_mata.pack(side="left")

        # Tombol masuk
        ctk.CTkButton(
            kartu_login,
            text="Masuk",
            width=360,
            height=48,
            corner_radius=24,
            fg_color=HIJAU,
            hover_color=HIJAU_TUA,
            font=("Arial", 15, "bold"),
            command=self.masuk
        ).pack(pady=(20, 15))

        # Tekan Enter = masuk
        self.bind("<Return>", lambda event: self.masuk())

    # ==============================
    # FUNGSI LOGIN
    # ==============================

    def masuk(self):
        username = self.entry_username.get()
        password = self.entry_password.get()

        if username == "admin" and password == "1234":
            self.berhasil = True
            self.after(150, self._tutup)    # tunda sedikit, biar animasi klik tombol selesai
        else:
            messagebox.showerror(
                "Login gagal",
                "Username atau password salah."
            )

    def _tutup(self):
        # batalkan semua tugas terjadwal CustomTkinter dulu, supaya tidak muncul
        # pesan "invalid command name ..." di terminal
        try:
            for aid in self.tk.call("after", "info"):
                try:
                    self.after_cancel(aid)
                except Exception:
                    pass
        except Exception:
            pass
        self.destroy()

    def lihat_password(self):
        if self.entry_password.cget("show") == "*":
            self.entry_password.configure(show="")
            self.tombol_mata.configure(text="Sembunyikan")
        else:
            self.entry_password.configure(show="*")
            self.tombol_mata.configure(text="Lihat")


# Supaya login.py masih bisa dites sendiri
if __name__ == "__main__":
    app = LoginApp()
    app.mainloop()