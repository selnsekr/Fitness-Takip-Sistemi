"""Profil ekranı — kullanıcı bilgisini güncelle."""

from __future__ import annotations

import customtkinter as ctk

from ...modeller import Sporcu
from ..tema import Renk, Font, Ikon
from ..bilesenler import (
    Kart, BirincilButon, IkincilButon, BilgiKutusu,
)
from .temel import TemelEkran


class ProfilEkrani(TemelEkran):
    BASLIK = "Profil"
    ALT_BASLIK = "Kişisel bilgilerini görüntüle ve güncelle"

    def olustur(self) -> None:
        s = self.sporcu
        assert s is not None

        # Bilgi kartı
        kart = Kart(self.govde)
        kart.pack(fill="x", pady=(0, 16))
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=24, pady=20)

        ust = ctk.CTkFrame(ic, fg_color="transparent")
        ust.pack(fill="x")
        bash_harf = (s.ad[:1] or "?").upper()
        ctk.CTkLabel(
            ust, text=bash_harf, font=(Font.AILE, 28, "bold"),
            text_color="#ffffff", width=72, height=72,
            fg_color=Renk.BIRINCIL, corner_radius=36,
        ).pack(side="left")
        bilgi = ctk.CTkFrame(ust, fg_color="transparent")
        bilgi.pack(side="left", fill="x", expand=True, padx=(16, 0))
        ctk.CTkLabel(
            bilgi, text=s.ad,
            font=(Font.AILE, 22, "bold"), text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(8, 0))
        ctk.CTkLabel(
            bilgi, text=f"@{s.kullanici_adi}  •  {s.yas} yaş  •  "
                        f"{s.cinsiyet}  •  {s.aktivite_seviyesi}",
            font=Font.NORMAL, text_color=Renk.METIN_SILIK, anchor="w",
        ).pack(fill="x")

        BirincilButon(
            ust, text=f"{Ikon.DUZENLE}  Düzenle",
            command=self._duzenle, width=140, height=36,
        ).pack(side="right", padx=(8, 0))

        # Hesaplamalar
        izgara = ctk.CTkFrame(ic, fg_color="transparent")
        izgara.pack(fill="x", pady=(20, 0))
        for i in range(4):
            izgara.grid_columnconfigure(i, weight=1, uniform="m")

        kutular = [
            ("BMI", f"{s.bmi():.2f}", s.bmi_kategori()),
            ("BMR", f"{s.bmr():.0f}", "kcal/gün (bazal)"),
            ("Günlük", f"{s.gunluk_kalori_ihtiyaci():.0f}", "kcal (bakım)"),
            ("Hedef", f"{s.hedef_kalori():.0f}", "kcal (önerilen)"),
        ]
        for i, (etk, dgr, alt) in enumerate(kutular):
            kt = ctk.CTkFrame(izgara, fg_color=Renk.YUZEY_2, corner_radius=8)
            kt.grid(row=0, column=i, sticky="we",
                    padx=(0 if i == 0 else 6, 0 if i == 3 else 6))
            ctk.CTkLabel(kt, text=etk, font=Font.KUCUK,
                         text_color=Renk.METIN_SILIK
                         ).pack(pady=(10, 2))
            ctk.CTkLabel(kt, text=dgr, font=(Font.AILE, 18, "bold"),
                         text_color=Renk.METIN
                         ).pack()
            ctk.CTkLabel(kt, text=alt, font=Font.KUCUK,
                         text_color=Renk.METIN_SILIK
                         ).pack(pady=(0, 10))

        # Vücut bilgisi
        kart2 = Kart(self.govde)
        kart2.pack(fill="x", pady=(0, 16))
        ic2 = ctk.CTkFrame(kart2, fg_color="transparent")
        ic2.pack(fill="x", padx=24, pady=18)
        ctk.CTkLabel(
            ic2, text="📐 Fiziksel Bilgiler",
            font=Font.ALT_BASLIK, text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 8))
        for etk, dgr in [
            ("Boy", f"{s.boy_cm:.0f} cm"),
            ("Kilo", f"{s.kilo_kg:.1f} kg"),
            ("Aktivite seviyesi", s.aktivite_seviyesi.title()),
            ("Hesap oluşturma", s.kayit_tarihi[:10]),
        ]:
            satir = ctk.CTkFrame(ic2, fg_color="transparent")
            satir.pack(fill="x", pady=2)
            ctk.CTkLabel(satir, text=etk, font=Font.NORMAL,
                         text_color=Renk.METIN_SILIK, anchor="w"
                         ).pack(side="left")
            ctk.CTkLabel(satir, text=dgr, font=(Font.AILE, 13, "bold"),
                         text_color=Renk.METIN, anchor="e"
                         ).pack(side="right")

        # İstatistikler
        kart3 = Kart(self.govde)
        kart3.pack(fill="x")
        ic3 = ctk.CTkFrame(kart3, fg_color="transparent")
        ic3.pack(fill="x", padx=24, pady=18)
        ctk.CTkLabel(
            ic3, text="📊 Aktivite İstatistikleri",
            font=Font.ALT_BASLIK, text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 8))
        for etk, dgr in [
            ("Toplam antrenman", str(len(s.antrenmanlar))),
            ("Toplam beslenme kaydı", str(len(s.beslenmeler))),
            ("Tartım sayısı", str(len(s.takip.kayitlar))),
            ("Program sayısı", str(len(s.programlar))),
            ("Hatırlatma sayısı", str(len(s.hatirlatmalar))),
            ("Kazanılan rozet", f"{len(s.rozetler)} / {len(self.app.gam.ROZETLER)}"),
        ]:
            satir = ctk.CTkFrame(ic3, fg_color="transparent")
            satir.pack(fill="x", pady=2)
            ctk.CTkLabel(satir, text=etk, font=Font.NORMAL,
                         text_color=Renk.METIN_SILIK, anchor="w"
                         ).pack(side="left")
            ctk.CTkLabel(satir, text=dgr, font=(Font.AILE, 13, "bold"),
                         text_color=Renk.METIN, anchor="e"
                         ).pack(side="right")

    def _duzenle(self) -> None:
        s = self.sporcu
        assert s is not None
        d = ProfilDuzenleDialog(self, s)
        self.wait_window(d)
        if d.sonuc is None:
            return
        s.ad = d.sonuc["ad"]
        s.yas = d.sonuc["yas"]
        s.boy_cm = d.sonuc["boy"]
        s.kilo_kg = d.sonuc["kilo"]
        s.aktivite_seviyesi = d.sonuc["aktivite"]
        s.kilo_kaydet(d.sonuc["kilo"])
        self.app.kaydet()
        self.app.sidebar_yenile()
        self.yenile()


# ════════════════════════════════════════════════════════════
class ProfilDuzenleDialog(ctk.CTkToplevel):
    def __init__(self, master, sporcu: Sporcu):
        super().__init__(master)
        self.title("Profili Düzenle")
        self.geometry("440x520")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass
        self.sonuc: dict | None = None

        ctk.CTkLabel(self, text="✏️  Profili Düzenle",
                     font=Font.BASLIK, text_color=Renk.METIN
                     ).pack(pady=(20, 12))

        govde = ctk.CTkScrollableFrame(self, fg_color=Renk.ARKAPLAN)
        govde.pack(fill="both", expand=True, padx=24)

        self.ad_e = self._alan(govde, "Ad Soyad", str(sporcu.ad))
        self.yas_e = self._alan(govde, "Yaş", str(sporcu.yas))
        self.boy_e = self._alan(govde, "Boy (cm)", str(sporcu.boy_cm))
        self.kilo_e = self._alan(govde, "Kilo (kg)", str(sporcu.kilo_kg))

        ctk.CTkLabel(govde, text="Aktivite seviyesi",
                     font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(8, 4))
        self.aktivite_v = ctk.StringVar(value=sporcu.aktivite_seviyesi)
        ctk.CTkOptionMenu(
            govde,
            values=["sedanter", "hafif", "orta", "yuksek", "ekstrem"],
            variable=self.aktivite_v, height=36, font=Font.NORMAL,
            fg_color=Renk.YUZEY, button_color=Renk.YUZEY_2,
            button_hover_color=Renk.YUZEY_HOVER,
            dropdown_fg_color=Renk.YUZEY, text_color=Renk.METIN,
        ).pack(fill="x", padx=4)

        dgm = ctk.CTkFrame(self, fg_color="transparent")
        dgm.pack(fill="x", padx=24, pady=20)
        IkincilButon(dgm, text="İptal", width=110,
                     command=self._iptal).pack(side="right")
        BirincilButon(dgm, text="Kaydet", width=120,
                      command=self._kaydet).pack(side="right", padx=(0, 8))

    def _alan(self, p, etk, mevcut=""):
        ctk.CTkLabel(p, text=etk, font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(8, 4))
        e = ctk.CTkEntry(
            p, font=Font.NORMAL, height=34,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN,
        )
        if mevcut:
            e.insert(0, mevcut)
        e.pack(fill="x", padx=4)
        return e

    def _kaydet(self) -> None:
        try:
            ad = self.ad_e.get().strip()
            if not ad:
                raise ValueError("Ad zorunlu")
            self.sonuc = {
                "ad": ad,
                "yas": int(self.yas_e.get()),
                "boy": float(self.boy_e.get().replace(",", ".")),
                "kilo": float(self.kilo_e.get().replace(",", ".")),
                "aktivite": self.aktivite_v.get(),
            }
            self.destroy()
        except ValueError as e:
            BilgiKutusu(self, "Geçersiz", str(e), tip="uyari").bekle()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()
