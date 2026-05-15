"""Ana uygulama penceresi — sidebar navigasyonu ve ekran yönlendirme."""

from __future__ import annotations
from typing import Type

import customtkinter as ctk

from ..modeller import Sporcu
from ..servisler import (
    VeriYoneticisi, EgzersizKutuphanesi,
    GamificationServisi, AnalizServisi, OneriServisi,
)
from .tema import Renk, Font, Ikon, PENCERE_GENISLIK, PENCERE_YUKSEKLIK, SIDEBAR_GENISLIK
from .bilesenler import SidebarButon, IlerlemeCubugu
from .giris import GirisCercevesi
from .ekranlar import (
    DashboardEkrani, AntrenmanEkrani, BeslenmeEkrani, HedefEkrani,
    ProgramEkrani, TakipEkrani, HatirlatmaEkrani, AnalizEkrani,
    RozetEkrani, ProfilEkrani,
)


class FitnessUygulamasi(ctk.CTk):
    """Ana CustomTkinter uygulaması."""

    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self.title("Fitness Takip Sistemi")
        self.geometry(f"{PENCERE_GENISLIK}x{PENCERE_YUKSEKLIK}")
        self.minsize(1100, 680)
        self.configure(fg_color=Renk.ARKAPLAN)

        # Servisler
        self.veri = VeriYoneticisi()
        self.kutuphane = EgzersizKutuphanesi()
        self.gam = GamificationServisi()
        self.analiz = AnalizServisi()
        self.oneri = OneriServisi()

        self.aktif_sporcu: Sporcu | None = None
        self.aktif_ekran: ctk.CTkFrame | None = None
        self.sidebar_butonlari: dict[str, SidebarButon] = {}
        self.giris_cercevesi: GirisCercevesi | None = None

        # Ekran kayıt tablosu
        self.ekran_siniflari: dict[str, Type[ctk.CTkFrame]] = {
            "dashboard": DashboardEkrani,
            "antrenman": AntrenmanEkrani,
            "beslenme": BeslenmeEkrani,
            "hedef": HedefEkrani,
            "program": ProgramEkrani,
            "takip": TakipEkrani,
            "hatirlatma": HatirlatmaEkrani,
            "analiz": AnalizEkrani,
            "rozetler": RozetEkrani,
            "profil": ProfilEkrani,
        }
        self.aktif_ekran_adi: str | None = None

        # Pencere kapatınca veriyi kaydet
        self.protocol("WM_DELETE_WINDOW", self._kapat)

        self._giris_ekrani_goster()

    # ─── Ekran geçişleri ──────────────────────────────────────
    def _giris_ekrani_goster(self) -> None:
        for child in self.winfo_children():
            child.destroy()
        self.giris_cercevesi = GirisCercevesi(
            self, self.veri, self._sporcu_secildi,
        )
        self.giris_cercevesi.pack(fill="both", expand=True)

    def _sporcu_secildi(self, sporcu: Sporcu) -> None:
        self.aktif_sporcu = sporcu
        self._ana_arayuz_olustur()

    def _ana_arayuz_olustur(self) -> None:
        for child in self.winfo_children():
            child.destroy()

        # Grid: sidebar | içerik
        self.grid_columnconfigure(0, weight=0, minsize=SIDEBAR_GENISLIK)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self, fg_color=Renk.SIDEBAR, corner_radius=0,
            width=SIDEBAR_GENISLIK,
        )
        self.sidebar.grid(row=0, column=0, sticky="nswe")
        self.sidebar.grid_propagate(False)
        self._sidebar_doldur()

        # İçerik alanı
        self.icerik = ctk.CTkFrame(
            self, fg_color=Renk.ARKAPLAN, corner_radius=0,
        )
        self.icerik.grid(row=0, column=1, sticky="nswe")

        self.ekran_goster("dashboard")

    def _sidebar_doldur(self) -> None:
        for child in self.sidebar.winfo_children():
            child.destroy()

        # Logo
        logo = ctk.CTkFrame(self.sidebar, fg_color="transparent", height=70)
        logo.pack(fill="x", pady=(16, 8))
        logo.pack_propagate(False)
        ctk.CTkLabel(
            logo, text="🏋️", font=(Font.AILE, 28),
        ).pack(side="left", padx=(20, 8))
        ic = ctk.CTkFrame(logo, fg_color="transparent")
        ic.pack(side="left", fill="y")
        ctk.CTkLabel(
            ic, text="FITNESS", font=(Font.AILE, 14, "bold"),
            text_color=Renk.METIN, anchor="w",
        ).pack(anchor="w", pady=(8, 0))
        ctk.CTkLabel(
            ic, text="TAKİP SİSTEMİ", font=(Font.AILE, 9),
            text_color=Renk.METIN_SILIK, anchor="w",
        ).pack(anchor="w")

        # Kullanıcı kartı
        s = self.aktif_sporcu
        assert s is not None
        kullanici_kart = ctk.CTkFrame(
            self.sidebar, fg_color=Renk.SIDEBAR_HOVER, corner_radius=10,
        )
        kullanici_kart.pack(fill="x", padx=14, pady=(8, 16))

        ust = ctk.CTkFrame(kullanici_kart, fg_color="transparent")
        ust.pack(fill="x", padx=12, pady=(12, 4))
        bash_harf = (s.ad[:1] or "?").upper()
        ctk.CTkLabel(
            ust, text=bash_harf,
            font=(Font.AILE, 14, "bold"),
            text_color="#ffffff", width=32, height=32,
            fg_color=Renk.BIRINCIL, corner_radius=16,
        ).pack(side="left")
        bilgi = ctk.CTkFrame(ust, fg_color="transparent")
        bilgi.pack(side="left", fill="x", expand=True, padx=(8, 0))
        ctk.CTkLabel(
            bilgi, text=s.ad, font=(Font.AILE, 12, "bold"),
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x")
        ctk.CTkLabel(
            bilgi, text=f"Lv {s.seviye}  •  {Ikon.ATES} {s.streak}",
            font=Font.KUCUK, text_color=Renk.METIN_SILIK, anchor="w",
        ).pack(fill="x")

        # XP barı
        sonraki_esik = self.gam.XP_SEVIYE_ESIK * s.seviye
        bu_seviye_min = self.gam.XP_SEVIYE_ESIK * (s.seviye - 1)
        oran = (s.xp - bu_seviye_min) / max(1, sonraki_esik - bu_seviye_min)
        IlerlemeCubugu(
            kullanici_kart, etiket=f"XP {s.xp} / {sonraki_esik}",
            oran=oran, renk=Renk.IKINCIL,
        ).pack(fill="x", padx=12, pady=(0, 12))

        # Navigasyon
        nav = [
            ("dashboard",  Ikon.DASHBOARD,  "Dashboard"),
            ("antrenman",  Ikon.ANTRENMAN,  "Antrenman"),
            ("beslenme",   Ikon.BESLENME,   "Beslenme"),
            ("hedef",      Ikon.HEDEF,      "Hedef"),
            ("program",    Ikon.PROGRAM,    "Program"),
            ("takip",      Ikon.TAKIP,      "Kilo / Ölçü"),
            ("hatirlatma", Ikon.HATIRLATMA, "Hatırlatma"),
            ("analiz",     Ikon.ANALIZ,     "Analiz"),
            ("rozetler",   Ikon.ROZET,      "Rozetler"),
            ("profil",     Ikon.PROFIL,     "Profil"),
        ]
        self.sidebar_butonlari.clear()
        for ad, ikon, etiket in nav:
            btn = SidebarButon(
                self.sidebar, ikon=ikon, etiket=etiket,
                komut=lambda a=ad: self.ekran_goster(a),
            )
            btn.pack(fill="x", padx=10, pady=2)
            self.sidebar_butonlari[ad] = btn

        # Alt: çıkış butonu
        alt = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        alt.pack(side="bottom", fill="x", padx=10, pady=12)
        SidebarButon(
            alt, ikon=Ikon.CIKIS, etiket="Çıkış Yap",
            komut=self._cikis,
        ).pack(fill="x")

    def ekran_goster(self, ad: str) -> None:
        if ad not in self.ekran_siniflari:
            return
        if self.aktif_ekran is not None:
            self.aktif_ekran.destroy()

        sinif = self.ekran_siniflari[ad]
        self.aktif_ekran = sinif(self.icerik, self)
        self.aktif_ekran.pack(fill="both", expand=True)
        self.aktif_ekran_adi = ad

        for kod, btn in self.sidebar_butonlari.items():
            btn.aktif_yap(kod == ad)

    def aktif_ekrani_yenile(self) -> None:
        if self.aktif_ekran_adi:
            self.ekran_goster(self.aktif_ekran_adi)

    def sidebar_yenile(self) -> None:
        if hasattr(self, "sidebar"):
            self._sidebar_doldur()
            # Aktif buton vurgusunu koru
            if self.aktif_ekran_adi:
                for kod, btn in self.sidebar_butonlari.items():
                    btn.aktif_yap(kod == self.aktif_ekran_adi)

    # ─── Yardımcılar ──────────────────────────────────────────
    def kaydet(self) -> None:
        self.veri.kaydet()

    def _cikis(self) -> None:
        self.veri.kaydet()
        self.aktif_sporcu = None
        self.aktif_ekran = None
        self.aktif_ekran_adi = None
        self._giris_ekrani_goster()

    def _kapat(self) -> None:
        try:
            self.veri.kaydet()
        finally:
            self.destroy()
