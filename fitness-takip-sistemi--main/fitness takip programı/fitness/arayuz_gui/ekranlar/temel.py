"""Tüm ekranların türediği taban sınıf."""

from __future__ import annotations
from typing import TYPE_CHECKING

import customtkinter as ctk

from ..tema import Renk, Font

if TYPE_CHECKING:
    from ..uygulama import FitnessUygulamasi


class TemelEkran(ctk.CTkFrame):
    """Başlık + scrollable içerik sahibi temel ekran."""

    BASLIK = ""
    ALT_BASLIK = ""

    def __init__(self, master, app: "FitnessUygulamasi"):
        super().__init__(master, fg_color=Renk.ARKAPLAN, corner_radius=0)
        self.app = app
        self.sporcu = app.aktif_sporcu

        # Üst başlık çubuğu
        baslik_cer = ctk.CTkFrame(
            self, fg_color=Renk.ARKAPLAN, corner_radius=0, height=72,
        )
        baslik_cer.pack(fill="x", padx=32, pady=(24, 0))
        baslik_cer.pack_propagate(False)
        ctk.CTkLabel(
            baslik_cer, text=self.BASLIK,
            font=Font.BUYUK_BASLIK, text_color=Renk.METIN, anchor="w",
        ).pack(anchor="w")
        if self.ALT_BASLIK:
            ctk.CTkLabel(
                baslik_cer, text=self.ALT_BASLIK,
                font=Font.NORMAL, text_color=Renk.METIN_SILIK, anchor="w",
            ).pack(anchor="w", pady=(2, 0))

        # Aksiyon alanı (sağ üst butonlar)
        self.aksiyon_alani = ctk.CTkFrame(baslik_cer, fg_color="transparent")
        self.aksiyon_alani.place(relx=1.0, rely=0.5, anchor="e")

        # Scroll edilebilir içerik
        self.govde = ctk.CTkScrollableFrame(
            self, fg_color=Renk.ARKAPLAN, corner_radius=0,
            scrollbar_button_color=Renk.YUZEY_2,
            scrollbar_button_hover_color=Renk.YUZEY_HOVER,
        )
        self.govde.pack(fill="both", expand=True, padx=24, pady=(16, 16))

        self.olustur()

    def olustur(self) -> None:
        """Alt sınıflar tarafından override edilir."""

    # ─── Yardımcılar ──────────────────────────────────────────
    def yenile(self) -> None:
        self.app.aktif_ekrani_yenile()
