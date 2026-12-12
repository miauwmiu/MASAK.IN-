"""Menyesuaikan skala CustomTkinter supaya jendela tidak melebihi layar (mis. layar Windows 150%)."""
import customtkinter as ctk


def sesuaikan_skala(lebar, tinggi, sisa_tinggi=140):
    """Panggil SEBELUM membuat jendela. lebar/tinggi = ukuran desain jendela."""
    try:
        import ctypes
        user32 = ctypes.windll.user32
        sw, sh = user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)
        dpi = user32.GetDpiForSystem() / 96
    except Exception:
        return  # bukan Windows / gagal baca layar: biarkan default

    fit = min(sw * 0.92 / (lebar * dpi), (sh - sisa_tinggi) / (tinggi * dpi), 1.0)
    fit = max(fit, 0.5)
    ctk.set_widget_scaling(fit)
    ctk.set_window_scaling(fit)