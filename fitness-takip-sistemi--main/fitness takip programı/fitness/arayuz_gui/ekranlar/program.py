"""Program (haftalık plan) ekranı."""

from __future__ import annotations

import customtkinter as ctk

from ...modeller import Program
from ..tema import Renk, Font, Ikon
from ..bilesenler import (
    Kart, BirincilButon, IkincilButon, TehlikeButon, BilgiKutusu, OnayKutusu,
)
from .temel import TemelEkran


class ProgramEkrani(TemelEkran):
    BASLIK = "Antrenman Programları"
    ALT_BASLIK = "Haftalık planlarını oluştur ve düzenle"

    def olustur(self) -> None:
        BirincilButon(
            self.aksiyon_alani, text=f"{Ikon.EKLE}  Yeni Program",
            command=self._yeni_program, width=160,
        ).pack(side="right")

        s = self.sporcu
        assert s is not None
        if not s.programlar:
            kart = Kart(self.govde)
            kart.pack(fill="x")
            ic = ctk.CTkFrame(kart, fg_color="transparent")
            ic.pack(padx=24, pady=40)
            ctk.CTkLabel(ic, text="📋", font=(Font.AILE, 48)
                         ).pack(pady=(0, 8))
            ctk.CTkLabel(ic, text="Henüz program yok",
                         font=Font.BASLIK, text_color=Renk.METIN
                         ).pack()
            ctk.CTkLabel(
                ic,
                text="Sağ üstteki '➕ Yeni Program' butonu ile başla.",
                font=Font.NORMAL, text_color=Renk.METIN_SILIK,
            ).pack(pady=(8, 0))
            return

        for p in s.programlar:
            self._program_karti(p).pack(fill="x", pady=8)

    def _program_karti(self, program: Program) -> Kart:
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=20, pady=16)

        ust = ctk.CTkFrame(ic, fg_color="transparent")
        ust.pack(fill="x")
        ctk.CTkLabel(
            ust, text=f"📋 {program.ad}", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(side="left")
        IkincilButon(
            ust, text="➕ Egzersiz", width=110, height=30,
            font=(Font.AILE, 12),
            command=lambda: self._egzersiz_ekle(program),
        ).pack(side="right", padx=(8, 0))
        TehlikeButon(
            ust, text="Sil", width=70, height=30,
            font=(Font.AILE, 12),
            command=lambda: self._sil(program),
        ).pack(side="right")
        if program.aciklama:
            ctk.CTkLabel(
                ic, text=program.aciklama, font=Font.KUCUK,
                text_color=Renk.METIN_SILIK, anchor="w",
            ).pack(fill="x", pady=(2, 10))

        # Haftalık ızgara (7 gün)
        hafta = ctk.CTkFrame(ic, fg_color="transparent")
        hafta.pack(fill="x", pady=(8, 0))
        for i in range(7):
            hafta.grid_columnconfigure(i, weight=1, uniform="g")
        for i, gun in enumerate(Program.GUNLER):
            kt = ctk.CTkFrame(
                hafta, fg_color=Renk.YUZEY_2, corner_radius=6,
            )
            kt.grid(row=0, column=i, sticky="nswe",
                    padx=(0 if i == 0 else 4, 0 if i == 6 else 4),
                    pady=2)
            ctk.CTkLabel(
                kt, text=gun.capitalize()[:3].upper(),
                font=(Font.AILE, 10, "bold"),
                text_color=Renk.IKINCIL,
            ).pack(pady=(8, 4))
            ezler = program.gunler.get(gun, [])
            if ezler:
                for ez in ezler:
                    ctk.CTkLabel(
                        kt, text=ez, font=Font.KUCUK,
                        text_color=Renk.METIN, wraplength=130,
                        justify="center",
                    ).pack(padx=4, pady=1)
            else:
                ctk.CTkLabel(
                    kt, text="—", font=Font.KUCUK,
                    text_color=Renk.METIN_KOYU,
                ).pack(pady=2)
            ctk.CTkLabel(kt, text="", height=4).pack()
        return kart

    # ─── Eylemler ─────────────────────────────────────────────
    def _yeni_program(self) -> None:
        d = ProgramDialog(self)
        self.wait_window(d)
        if d.sonuc is None or self.sporcu is None:
            return
        self.sporcu.program_ekle(Program(**d.sonuc))
        self.app.kaydet()
        self.yenile()

    def _sil(self, program: Program) -> None:
        if OnayKutusu(self, "Programı Sil",
                      f"'{program.ad}' silinsin mi?").cevap_al():
            assert self.sporcu is not None
            self.sporcu.programlar.remove(program)
            self.app.kaydet()
            self.yenile()

    def _egzersiz_ekle(self, program: Program) -> None:
        adlar = [e.ad for e in self.app.kutuphane.tum_egzersizler()]
        d = ProgramEgzersizDialog(self, adlar)
        self.wait_window(d)
        if d.sonuc is None:
            return
        try:
            program.gune_ekle(d.sonuc["gun"], d.sonuc["egzersiz"])
            self.app.kaydet()
            self.yenile()
        except ValueError as e:
            BilgiKutusu(self, "Hata", str(e), tip="hata").bekle()


# ════════════════════════════════════════════════════════════
class ProgramDialog(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Yeni Program")
        self.geometry("420x320")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass
        self.sonuc: dict | None = None

        ctk.CTkLabel(self, text="📋  Yeni Program",
                     font=Font.BASLIK, text_color=Renk.METIN
                     ).pack(pady=(20, 12))

        govde = ctk.CTkFrame(self, fg_color=Renk.ARKAPLAN)
        govde.pack(fill="both", expand=True, padx=24)

        ctk.CTkLabel(govde, text="Program adı",
                     font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4)
        self.ad_e = ctk.CTkEntry(
            govde, font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text="Üst-Alt Split",
        )
        self.ad_e.pack(fill="x", padx=4, pady=(2, 8))

        ctk.CTkLabel(govde, text="Açıklama (opsiyonel)",
                     font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4)
        self.aciklama_e = ctk.CTkEntry(
            govde, font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text="Haftada 4 gün",
        )
        self.aciklama_e.pack(fill="x", padx=4, pady=(2, 0))

        dgm = ctk.CTkFrame(self, fg_color="transparent")
        dgm.pack(fill="x", padx=24, pady=20)
        IkincilButon(dgm, text="İptal", width=110,
                     command=self._iptal).pack(side="right")
        BirincilButon(dgm, text="Oluştur", width=120,
                      command=self._kaydet).pack(side="right", padx=(0, 8))

    def _kaydet(self) -> None:
        ad = self.ad_e.get().strip()
        if not ad:
            BilgiKutusu(self, "Eksik", "Program adı zorunlu.",
                        tip="uyari").bekle()
            return
        self.sonuc = {"ad": ad, "aciklama": self.aciklama_e.get().strip()}
        self.destroy()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()


# ════════════════════════════════════════════════════════════
class ProgramEgzersizDialog(ctk.CTkToplevel):
    def __init__(self, master, egzersiz_adlari: list[str]):
        super().__init__(master)
        self.title("Egzersiz Ekle")
        self.geometry("400x300")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass
        self.sonuc: dict | None = None

        ctk.CTkLabel(self, text="Programa Egzersiz Ekle",
                     font=Font.BASLIK, text_color=Renk.METIN
                     ).pack(pady=(20, 16))

        govde = ctk.CTkFrame(self, fg_color=Renk.ARKAPLAN)
        govde.pack(fill="both", expand=True, padx=24)

        ctk.CTkLabel(govde, text="Gün", font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4)
        self.gun_v = ctk.StringVar(value="pazartesi")
        ctk.CTkOptionMenu(
            govde,
            values=["pazartesi", "sali", "carsamba", "persembe",
                    "cuma", "cumartesi", "pazar"],
            variable=self.gun_v,
            font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, button_color=Renk.YUZEY_2,
            button_hover_color=Renk.YUZEY_HOVER,
            dropdown_fg_color=Renk.YUZEY, text_color=Renk.METIN,
        ).pack(fill="x", padx=4, pady=(2, 8))

        ctk.CTkLabel(govde, text="Egzersiz", font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4)
        self.egz_v = ctk.StringVar(value=egzersiz_adlari[0] if egzersiz_adlari else "")
        ctk.CTkOptionMenu(
            govde, values=egzersiz_adlari, variable=self.egz_v,
            font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, button_color=Renk.YUZEY_2,
            button_hover_color=Renk.YUZEY_HOVER,
            dropdown_fg_color=Renk.YUZEY, text_color=Renk.METIN,
        ).pack(fill="x", padx=4, pady=(2, 0))

        dgm = ctk.CTkFrame(self, fg_color="transparent")
        dgm.pack(fill="x", padx=24, pady=20)
        IkincilButon(dgm, text="İptal", width=110,
                     command=self._iptal).pack(side="right")
        BirincilButon(dgm, text="Ekle", width=120,
                      command=self._kaydet).pack(side="right", padx=(0, 8))

    def _kaydet(self) -> None:
        self.sonuc = {"gun": self.gun_v.get(), "egzersiz": self.egz_v.get()}
        self.destroy()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()
