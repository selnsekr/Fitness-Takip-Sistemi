"""Kilo / ölçü takip ekranı."""

from __future__ import annotations
from datetime import date

import customtkinter as ctk

from ..tema import Renk, Font, Ikon
from ..bilesenler import (
    Kart, BirincilButon, IkincilButon, BilgiKutusu, IlerlemeCubugu,
)
from .temel import TemelEkran


class TakipEkrani(TemelEkran):
    BASLIK = "Kilo / Ölçü Takibi"
    ALT_BASLIK = "Vücut ağırlığı ve çevre ölçüm geçmişin"

    def olustur(self) -> None:
        BirincilButon(
            self.aksiyon_alani, text=f"{Ikon.EKLE}  Yeni Tartım",
            command=self._tartim_ekle, width=160,
        ).pack(side="right")

        s = self.sporcu
        assert s is not None
        kayitlar = s.takip.kayitlar

        # Özet kartı
        self._ozet_karti(kayitlar).pack(fill="x", pady=(0, 16))

        # Tablo / liste
        if kayitlar:
            self._tablo_karti(kayitlar).pack(fill="x")
        else:
            kt = Kart(self.govde)
            kt.pack(fill="x")
            ctk.CTkLabel(
                kt, text="📊", font=(Font.AILE, 36),
            ).pack(pady=(28, 4))
            ctk.CTkLabel(
                kt, text="Henüz tartım kaydı yok",
                font=Font.BASLIK, text_color=Renk.METIN,
            ).pack()
            ctk.CTkLabel(
                kt,
                text="Sağ üstteki '➕ Yeni Tartım' ile başla.",
                font=Font.NORMAL, text_color=Renk.METIN_SILIK,
            ).pack(pady=(4, 28))

    def _ozet_karti(self, kayitlar: list) -> Kart:
        s = self.sporcu
        assert s is not None
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=24, pady=18)
        ctk.CTkLabel(
            ic, text="⚖️ Mevcut Durum", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 12))

        izgara = ctk.CTkFrame(ic, fg_color="transparent")
        izgara.pack(fill="x")
        for i in range(4):
            izgara.grid_columnconfigure(i, weight=1, uniform="m")

        son_kilo = kayitlar[-1].kilo if kayitlar else s.kilo_kg
        deg_30 = s.takip.kilo_degisimi(30) if kayitlar else None
        deg_7 = s.takip.kilo_degisimi(7) if kayitlar else None

        kutular = [
            ("Mevcut Kilo", f"{son_kilo:.1f} kg", Renk.METIN),
            ("BMI", f"{s.bmi():.1f}",
             self._bmi_renk(s.bmi())),
            ("7 günlük", self._fark_metin(deg_7), self._fark_renk(deg_7)),
            ("30 günlük", self._fark_metin(deg_30), self._fark_renk(deg_30)),
        ]
        for i, (etk, dgr, rnk) in enumerate(kutular):
            kt = ctk.CTkFrame(izgara, fg_color=Renk.YUZEY_2, corner_radius=8)
            kt.grid(row=0, column=i, sticky="we",
                    padx=(0 if i == 0 else 6, 0 if i == 3 else 6))
            ctk.CTkLabel(kt, text=etk, font=Font.KUCUK,
                         text_color=Renk.METIN_SILIK
                         ).pack(pady=(10, 2))
            ctk.CTkLabel(kt, text=dgr, font=(Font.AILE, 18, "bold"),
                         text_color=rnk
                         ).pack(pady=(0, 10))

        if s.hedef:
            oran = s.hedef.ilerleme_yuzdesi(s.kilo_kg) / 100
            IlerlemeCubugu(
                ic, etiket=f"Hedefe ilerleme  •  {s.hedef.tip.replace('_', ' ').title()}",
                oran=oran, renk=Renk.BASARI,
            ).pack(fill="x", pady=(16, 0))
        return kart

    def _tablo_karti(self, kayitlar: list) -> Kart:
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=20, pady=16)
        ctk.CTkLabel(
            ic, text="📅 Geçmiş Ölçümler", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 8))

        # Başlık satırı (Silme butonu için boş bir başlık alanı eklendi)
        baslik = ctk.CTkFrame(ic, fg_color=Renk.YUZEY_2, corner_radius=6)
        baslik.pack(fill="x", pady=(0, 4))
        for etk, gen in [("Tarih", 110), ("Kilo", 70), ("Bel", 70),
                         ("Göğüs", 70), ("Kalça", 70), ("Kol", 70), ("Bacak", 70), ("", 40)]:
            ctk.CTkLabel(
                baslik, text=etk, font=(Font.AILE, 11, "bold"),
                text_color=Renk.METIN_SILIK, width=gen, anchor="w",
            ).pack(side="left", padx=8, pady=8)

        for k in reversed(kayitlar):
            satir = ctk.CTkFrame(ic, fg_color=Renk.YUZEY_2, corner_radius=6)
            satir.pack(fill="x", pady=2)
            
            # Veri Sütunları
            for dgr, gen, kalin in [
                (k.tarih, 110, True),
                (f"{k.kilo:.1f}", 70, True),
                (self._opt(k.bel), 70, False),
                (self._opt(k.gogus), 70, False),
                (self._opt(k.kalca), 70, False),
                (self._opt(k.kol), 70, False),
                (self._opt(k.bacak), 70, False),
            ]:
                font = (Font.AILE, 12, "bold") if kalin else Font.KUCUK
                ctk.CTkLabel(
                    satir, text=dgr, font=font,
                    text_color=Renk.METIN, width=gen, anchor="w",
                ).pack(side="left", padx=8, pady=6)
                
            # Silme Butonu
            sil_btn = ctk.CTkButton(
                satir, text="🗑️", width=36, height=28,
                fg_color="transparent", hover_color="#EF4444", text_color=Renk.METIN_SILIK,
                command=lambda kayit=k: self._olcum_sil(kayit)
            )
            sil_btn.pack(side="left", padx=(0, 8))
            
        return kart

    # ─── Eylemler ────────────────────────────────────────────
    def _tartim_ekle(self) -> None:
        s = self.sporcu
        assert s is not None
        d = TartimDialog(self, s.kilo_kg)
        self.wait_window(d)
        if d.sonuc is None:
            return
        olculer = {k: v for k, v in d.sonuc.items()
                   if k != "kilo" and v is not None}
        s.kilo_kaydet(d.sonuc["kilo"], **olculer)
        self.app.gam.xp_ver(s, "kilo_kaydi")
        kazanilan = self.app.gam.hedef_basari_kontrol(s)
        self.app.kaydet()
        self.app.sidebar_yenile()
        if kazanilan:
            BilgiKutusu(
                self, "Tebrikler!",
                f"🏆 Yeni rozet:\n{self.app.gam.rozet_aciklamasi(kazanilan[0])}",
                tip="basari",
            ).bekle()
        self.yenile()

    def _olcum_sil(self, kayit) -> None:
        """Seçilen tartım kaydını sistemden siler."""
        s = self.sporcu
        if kayit in s.takip.kayitlar:
            s.takip.kayitlar.remove(kayit)
            
            # Eğer son kilo silindiyse sporcunun mevcut kilosunu da güncelle
            if s.takip.kayitlar:
                s.kilo_kg = s.takip.kayitlar[-1].kilo
            
            self.app.kaydet()
            self.app.sidebar_yenile()
            self.yenile()

    @staticmethod
    def _opt(deger):
        return f"{deger:.1f}" if deger else "—"

    @staticmethod
    def _fark_metin(deg):
        if deg is None:
            return "—"
        return f"{deg:+.1f} kg"

    @staticmethod
    def _fark_renk(deg):
        if deg is None:
            return Renk.METIN_SILIK
        if deg < 0:
            return Renk.BASARI
        if deg > 0:
            return Renk.UYARI
        return Renk.METIN

    @staticmethod
    def _bmi_renk(bmi):
        if bmi < 18.5: return Renk.IKINCIL
        if bmi < 25:   return Renk.BASARI
        if bmi < 30:   return Renk.UYARI
        return Renk.HATA


# ════════════════════════════════════════════════════════════
class TartimDialog(ctk.CTkToplevel):
    def __init__(self, master, mevcut_kilo: float):
        super().__init__(master)
        self.title("Yeni Tartım")
        self.geometry("420x600")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass
        self.sonuc: dict | None = None

        ctk.CTkLabel(self, text="⚖️  Yeni Tartım",
                     font=Font.BASLIK, text_color=Renk.METIN
                     ).pack(pady=(20, 12))

        govde = ctk.CTkScrollableFrame(self, fg_color=Renk.ARKAPLAN)
        govde.pack(fill="both", expand=True, padx=24)

        self.kilo_e = self._alan(govde, "Kilo (kg)", str(mevcut_kilo))
        ctk.CTkLabel(govde, text="Vücut Çevre Ölçümleri (cm — opsiyonel)",
                     font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN_SILIK, anchor="w"
                     ).pack(fill="x", padx=4, pady=(16, 8))
        self.bel_e = self._alan(govde, "Bel", "")
        self.gogus_e = self._alan(govde, "Göğüs", "")
        self.kalca_e = self._alan(govde, "Kalça", "")
        self.kol_e = self._alan(govde, "Kol", "")
        self.bacak_e = self._alan(govde, "Bacak", "")

        dgm = ctk.CTkFrame(self, fg_color="transparent")
        dgm.pack(fill="x", padx=24, pady=16)
        IkincilButon(dgm, text="İptal", width=110,
                     command=self._iptal).pack(side="right")
        BirincilButon(dgm, text="Kaydet", width=120,
                      command=self._kaydet).pack(side="right", padx=(0, 8))

    def _alan(self, p, etk, ipucu=""):
        ctk.CTkLabel(p, text=etk, font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(8, 4))
        e = ctk.CTkEntry(
            p, font=Font.NORMAL, height=34,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text=ipucu,
        )
        if ipucu:
            e.insert(0, ipucu) if ipucu and not ipucu.replace(".", "").isdigit() else None
        e.pack(fill="x", padx=4)
        return e

    def _opt(self, e):
        v = e.get().strip().replace(",", ".")
        if not v:
            return None
        try:
            f = float(v)
            return f if f > 0 else None
        except ValueError:
            return None

    def _kaydet(self) -> None:
        try:
            self.sonuc = {
                "kilo": float(self.kilo_e.get().replace(",", ".")),
                "bel": self._opt(self.bel_e),
                "gogus": self._opt(self.gogus_e),
                "kalca": self._opt(self.kalca_e),
                "kol": self._opt(self.kol_e),
                "bacak": self._opt(self.bacak_e),
            }
            self.destroy()
        except ValueError:
            BilgiKutusu(self, "Geçersiz", "Kilo zorunlu ve sayı olmalı.",
                        tip="uyari").bekle()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()