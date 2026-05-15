"""Analiz / rapor ekranı."""

from __future__ import annotations

import customtkinter as ctk

from ..tema import Renk, Font
from ..bilesenler import Kart
from .temel import TemelEkran


class AnalizEkrani(TemelEkran):
    BASLIK = "Analiz & Raporlar"
    ALT_BASLIK = "Günlük, haftalık ve performans değerlendirmesi"

    def olustur(self) -> None:
        s = self.sporcu
        assert s is not None
        s.streak = self.app.analiz.streak_hesapla(s) or s.streak

        tab = ctk.CTkTabview(
            self.govde, fg_color=Renk.YUZEY,
            segmented_button_fg_color=Renk.YUZEY_2,
            segmented_button_selected_color=Renk.BIRINCIL,
            segmented_button_selected_hover_color=Renk.BIRINCIL_HOVER,
            segmented_button_unselected_color=Renk.YUZEY_2,
            segmented_button_unselected_hover_color=Renk.YUZEY_HOVER,
            text_color=Renk.METIN,
        )
        tab.pack(fill="both", expand=True)
        tab.add("Günlük")
        tab.add("Haftalık")
        tab.add("Performans")

        self._rapor_yaz(tab.tab("Günlük"),
                        self.app.analiz.gunluk_rapor(s))
        self._rapor_yaz(tab.tab("Haftalık"),
                        self.app.analiz.haftalik_rapor(s))
        self._rapor_yaz(tab.tab("Performans"),
                        self.app.analiz.performans_analizi(s))

    def _rapor_yaz(self, parent, metin: str) -> None:
        kart = Kart(parent)
        kart.pack(fill="both", expand=True, padx=12, pady=12)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="both", expand=True, padx=20, pady=18)
        for satir in metin.split("\n"):
            font = Font.NORMAL
            renk = Renk.METIN
            if satir.startswith(("📅", "📊", "🎯", "🏆")):
                font = (Font.AILE, 16, "bold")
            elif satir.startswith("─"):
                renk = Renk.METIN_KOYU
            elif satir.startswith("  "):
                renk = Renk.METIN_SILIK
            ctk.CTkLabel(
                ic, text=satir, font=font,
                text_color=renk, anchor="w", justify="left",
            ).pack(fill="x", pady=1)
