"""Hatırlatma ekranı."""

from __future__ import annotations
from datetime import datetime

import customtkinter as ctk

from ...modeller import Hatirlatma
from ..tema import Renk, Font, Ikon
from ..bilesenler import (
    Kart, BirincilButon, IkincilButon, TehlikeButon, BilgiKutusu, OnayKutusu,
)
from .temel import TemelEkran


class HatirlatmaEkrani(TemelEkran):
    BASLIK = "Hatırlatmalar"
    ALT_BASLIK = "Antrenman, su, ölçüm vb. için günlük hatırlatıcılar"

    def olustur(self) -> None:
        BirincilButon(
            self.aksiyon_alani, text=f"{Ikon.EKLE}  Yeni Hatırlatma",
            command=self._ekle, width=180,
        ).pack(side="right")

        s = self.sporcu
        assert s is not None

        # Yaklaşan
        yaklasanlar = [h for h in s.hatirlatmalar
                       if h.aktif and h.yaklasiyor_mu(esik_dk=180)]
        if yaklasanlar:
            kart = Kart(self.govde)
            kart.pack(fill="x", pady=(0, 12))
            ic = ctk.CTkFrame(kart, fg_color="transparent")
            ic.pack(fill="x", padx=20, pady=14)
            ctk.CTkLabel(
                ic, text="⏰ Önümüzdeki 3 saat",
                font=Font.ALT_BASLIK, text_color=Renk.UYARI, anchor="w",
            ).pack(fill="x", pady=(0, 6))
            for h in yaklasanlar:
                ctk.CTkLabel(
                    ic, text=f"  • {h.saat}  —  {h.mesaj}",
                    font=Font.NORMAL, text_color=Renk.METIN, anchor="w",
                ).pack(fill="x")

        if not s.hatirlatmalar:
            kart = Kart(self.govde)
            kart.pack(fill="x")
            ctk.CTkLabel(kart, text="🔔", font=(Font.AILE, 48)
                         ).pack(pady=(28, 4))
            ctk.CTkLabel(kart, text="Henüz hatırlatma yok",
                         font=Font.BASLIK, text_color=Renk.METIN
                         ).pack()
            ctk.CTkLabel(kart, text="Sağ üstten yeni hatırlatma ekle.",
                         font=Font.NORMAL, text_color=Renk.METIN_SILIK
                         ).pack(pady=(4, 28))
            return

        # Tüm hatırlatmalar
        kart = Kart(self.govde)
        kart.pack(fill="x")
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=20, pady=16)
        ctk.CTkLabel(ic, text="🔔 Tüm Hatırlatmalar",
                     font=Font.ALT_BASLIK, text_color=Renk.METIN, anchor="w",
                     ).pack(fill="x", pady=(0, 8))

        for i, h in enumerate(s.hatirlatmalar):
            self._satir(ic, h, i)

    def _satir(self, parent, h: Hatirlatma, idx: int) -> None:
        satir = ctk.CTkFrame(parent, fg_color=Renk.YUZEY_2, corner_radius=8)
        satir.pack(fill="x", pady=3)

        durum_renk = Renk.BASARI if h.aktif else Renk.METIN_KOYU
        ctk.CTkLabel(
            satir, text="●", font=(Font.AILE, 16),
            text_color=durum_renk, width=24,
        ).pack(side="left", padx=(10, 0), pady=10)

        ic = ctk.CTkFrame(satir, fg_color="transparent")
        ic.pack(side="left", fill="both", expand=True, pady=8)
        ust = ctk.CTkFrame(ic, fg_color="transparent")
        ust.pack(fill="x")
        ctk.CTkLabel(ust, text=h.saat,
                     font=(Font.AILE, 14, "bold"),
                     text_color=Renk.METIN
                     ).pack(side="left")
        ctk.CTkLabel(ust, text=f"  [{h.tip}]",
                     font=Font.KUCUK, text_color=Renk.IKINCIL,
                     ).pack(side="left")
        ctk.CTkLabel(ic, text=h.mesaj, font=Font.NORMAL,
                     text_color=Renk.METIN_SILIK, anchor="w"
                     ).pack(fill="x")

        IkincilButon(
            satir, text="Aç" if not h.aktif else "Kapat",
            width=70, height=28, font=(Font.AILE, 11),
            command=lambda: self._toggle(h),
        ).pack(side="right", padx=(0, 8))
        TehlikeButon(
            satir, text="🗑", width=36, height=28,
            font=(Font.AILE, 12),
            command=lambda: self._sil(h),
        ).pack(side="right", padx=(0, 8))

    def _ekle(self) -> None:
        d = HatirlatmaDialog(self)
        self.wait_window(d)
        if d.sonuc is None or self.sporcu is None:
            return
        self.sporcu.hatirlatma_ekle(Hatirlatma(**d.sonuc))
        self.app.kaydet()
        self.yenile()

    def _toggle(self, h: Hatirlatma) -> None:
        h.aktif = not h.aktif
        self.app.kaydet()
        self.yenile()

    def _sil(self, h: Hatirlatma) -> None:
        if OnayKutusu(self, "Sil", f"'{h.mesaj}' silinsin mi?").cevap_al():
            assert self.sporcu is not None
            self.sporcu.hatirlatmalar.remove(h)
            self.app.kaydet()
            self.yenile()


# ════════════════════════════════════════════════════════════
class HatirlatmaDialog(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Yeni Hatırlatma")
        self.geometry("420x440")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass
        self.sonuc: dict | None = None

        ctk.CTkLabel(self, text="🔔  Yeni Hatırlatma",
                     font=Font.BASLIK, text_color=Renk.METIN
                     ).pack(pady=(20, 12))

        govde = ctk.CTkFrame(self, fg_color=Renk.ARKAPLAN)
        govde.pack(fill="both", expand=True, padx=24)

        self.mesaj_e = self._alan(
            govde, "Mesaj", "Antrenman zamanı!",
        )
        self.saat_e = self._alan(govde, "Saat (HH:MM)", "18:00")
        self.saat_e.delete(0, "end")
        self.saat_e.insert(0, "18:00")

        ctk.CTkLabel(govde, text="Tip", font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(8, 4))
        self.tip_v = ctk.StringVar(value="antrenman")
        ctk.CTkOptionMenu(
            govde, values=list(Hatirlatma.TIPLER),
            variable=self.tip_v, height=36, font=Font.NORMAL,
            fg_color=Renk.YUZEY, button_color=Renk.YUZEY_2,
            button_hover_color=Renk.YUZEY_HOVER,
            dropdown_fg_color=Renk.YUZEY, text_color=Renk.METIN,
        ).pack(fill="x", padx=4)

        dgm = ctk.CTkFrame(self, fg_color="transparent")
        dgm.pack(fill="x", padx=24, pady=20)
        IkincilButon(dgm, text="İptal", width=110,
                     command=self._iptal).pack(side="right")
        BirincilButon(dgm, text="Ekle", width=120,
                      command=self._kaydet).pack(side="right", padx=(0, 8))

    def _alan(self, p, etk, ipucu=""):
        ctk.CTkLabel(p, text=etk, font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(8, 4))
        e = ctk.CTkEntry(
            p, font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text=ipucu,
        )
        e.pack(fill="x", padx=4)
        return e

    def _kaydet(self) -> None:
        try:
            mesaj = self.mesaj_e.get().strip()
            saat = self.saat_e.get().strip()
            if not mesaj:
                raise ValueError("Mesaj zorunlu")
            datetime.strptime(saat, "%H:%M")
            self.sonuc = {
                "mesaj": mesaj, "saat": saat, "tip": self.tip_v.get(),
            }
            self.destroy()
        except ValueError as e:
            BilgiKutusu(self, "Geçersiz",
                        f"Kontrol et:\n{e}", tip="uyari").bekle()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()
