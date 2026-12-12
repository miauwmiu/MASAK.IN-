from login import LoginApp
from app_utama import MainApp


def main():
    login = LoginApp()
    login.mainloop()
    if login.berhasil:        # kalau jendela login ditutup tanpa masuk, berhenti
        print("Login berhasil, membuka halaman utama...", flush=True)
        app = MainApp()
        app.mainloop()
        print("Jendela utama ditutup.", flush=True)
    else:
        print("Login ditutup tanpa masuk.", flush=True)


if __name__ == "__main__":
    main()