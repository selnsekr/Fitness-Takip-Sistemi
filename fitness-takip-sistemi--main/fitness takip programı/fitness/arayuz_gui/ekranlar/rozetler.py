"""Rozet & seviye ekranı."""

from __future__ import annotations

import customtkinter as ctk

from ..tema import Renk, Font, Ikon
from ..bilesenler import Kart, IlerlemeCubugu
from .temel import TemelEkran


class RozetEkrani(TemelEkran):
    BASLIK = "Rozetler & Seviye"
    ALT_BASLIK = "Tüm başarılarını gör — kilitliler için ipuçları"

    def olustur(self) -> None:
        s = self.sporcu
        assert s is not None

        # Üst — Seviye + XP
        ust = Kart(self.govde)
        ust.pack(fill="x", pady=(0, 16))
        ic = ctk.CTkFrame(ust, fg_color="transparent")
        ic.pack(fill="x", padx=24, pady=20)

        bash = ctk.CTkFrame(ic, fg_color="transparent")
        bash.pack(fill="x")
        ctk.CTkLabel(
            bash, text=f"{Ikon.YILDIZ}  Seviye {s.seviye}",
            font=(Font.AILE, 26, "bold"), text_color=Renk.SARI,
        ).pack(side="left")
        ctk.CTkLabel(
            bash, text=f"{Ikon.ATES}  {s.streak} gün streak",
            font=(Font.AILE, 14, "bold"), text_color=Renk.UYARI,
        ).pack(side="right")

        sonraki = self.app.gam.XP_SEVIYE_ESIK * s.seviye
        bu_min = self.app.gam.XP_SEVIYE_ESIK * (s.seviye - 1)
        oran = (s.xp - bu_min) / max(1, sonraki - bu_min)
        IlerlemeCubugu(
            ic,
            etiket=f"XP {s.xp} / {sonraki}  •  Sonraki seviyeye {sonraki - s.xp} XP",
            oran=oran, renk=Renk.IKINCIL,
        ).pack(fill="x", pady=(14, 0))

        ctk.CTkLabel(
            ic,
            text=f"🏆  {len(s.rozetler)} / {len(self.app.gam.ROZETLER)} rozet kazanıldı",
            font=Font.NORMAL, text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(12, 0))

        # Rozet ızgarası
        kart = Kart(self.govde)
        kart.pack(fill="both", expand=True)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="both", expand=True, padx=20, pady=16)
        ctk.CTkLabel(
            ic, text="🏆  Rozet Koleksiyonu",
            font=Font.ALT_BASLIK, text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 12))

        izgara = ctk.CTkFrame(ic, fg_color="transparent")
        izgara.pack(fill="x")
        sutun_sayisi = 3
        for i in range(sutun_sayisi):
            izgara.grid_columnconfigure(i, weight=1, uniform="r")

        for i, (anahtar, bilgi) in enumerate(self.app.gam.ROZETLER.items()):
            kazanildi = anahtar in s.rozetler
            sutun = i % sutun_sayisi
            satir_no = i // sutun_sayisi
            self._rozet_kart(izgara, bilgi, kazanildi).grid(
                row=satir_no, column=sutun, sticky="we", padx=6, pady=6,
            )

    def _rozet_kart(self, parent, bilgi: dict, kazanildi: bool) -> ctk.CTkFrame:
        renk = Renk.SARI if kazanildi else Renk.YUZEY_2
        kart = ctk.CTkFrame(
            parent, fg_color=Renk.YUZEY_2 if kazanildi else Renk.ARKAPLAN,
            corner_radius=10, border_width=2,
            border_color=renk if kazanildi else Renk.KENARLIK,
        )
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="both", expand=True, padx=14, pady=14)

        ad = bilgi["ad"]
        ikon = ad.split()[0] if ad and ad[0] in "🥇💪🏋️🔥🚀🎯🏆🥗⭐🌟" else "🏅"
        ctk.CTkLabel(
            ic, text=ikon, font=(Font.AILE, 32),
            text_color=Renk.METIN if kazanildi else Renk.METIN_KOYU,
        ).pack()
        ctk.CTkLabel(
            ic, text=" ".join(ad.split()[1:]) or ad,
            font=(Font.AILE, 13, "bold"),
            text_color=Renk.METIN if kazanildi else Renk.METIN_SILIK,
        ).pack(pady=(4, 4))
        ctk.CTkLabel(
            ic, text=bilgi["aciklama"],
            font=Font.KUCUK,
            text_color=Renk.METIN_SILIK if kazanildi else Renk.METIN_KOYU,
            wraplength=200, justify="center",
        ).pack()
        if not kazanildi:
            ctk.CTkLabel(
                ic, text="🔒 KİLİTLİ", font=(Font.AILE, 10, "bold"),
                text_color=Renk.METIN_KOYU,
            ).pack(pady=(8, 0))
        else:
            ctk.CTkLabel(
                ic, text="✓ KAZANILDI", font=(Font.AILE, 10, "bold"),
                text_color=Renk.BASARI,
            ).pack(pady=(8, 0))
        return kart
