"""Beslenme ekranı."""

from __future__ import annotations
from datetime import date

import customtkinter as ctk

from ...modeller import Beslenme, Ogun, Yiyecek
from ..tema import Renk, Font, Ikon
from ..bilesenler import (
    Kart, BirincilButon, IkincilButon, BilgiKutusu, IlerlemeCubugu,
)
from .temel import TemelEkran


class BeslenmeEkrani(TemelEkran):
    BASLIK = "Beslenme"
    ALT_BASLIK = "Öğünlerini ve makro değerlerini takip et"

    def olustur(self) -> None:
        BirincilButon(
            self.aksiyon_alani, text=f"{Ikon.EKLE}  Yiyecek Ekle",
            command=self._yiyecek_ekle, width=160,
        ).pack(side="right", padx=(8, 0))
        IkincilButon(
            self.aksiyon_alani, text="💧 Su Ekle",
            command=self._su_ekle, width=110,
        ).pack(side="right")

        # Bugünkü makro özeti
        self._bugun_ozeti().pack(fill="x", pady=(0, 16))

        # Bugünkü öğünler
        self._bugun_ogunleri().pack(fill="x", pady=(0, 16))

        # Geçmiş
        self._gecmis().pack(fill="x")

    def _bugun(self) -> Beslenme | None:
        s = self.sporcu
        assert s is not None
        bugun = date.today().isoformat()
        return next((b for b in s.beslenmeler if b.tarih == bugun), None)

    def _bugunu_olustur(self) -> Beslenme:
        s = self.sporcu
        assert s is not None
        besl = self._bugun()
        if besl is None:
            besl = Beslenme(tarih=date.today().isoformat())
            s.beslenme_ekle(besl)
        return besl

    def _bugun_ozeti(self) -> Kart:
        s = self.sporcu
        assert s is not None
        besl = self._bugun()
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=20, pady=16)

        ctk.CTkLabel(
            ic, text=f"📅 Bugün — {date.today().isoformat()}",
            font=Font.ALT_BASLIK, text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 12))

        kal = besl.toplam_kalori if besl else 0.0
        hedef_kal = s.hedef_kalori()
        oran = min(1.0, kal / hedef_kal) if hedef_kal else 0.0

        # Kalori barı
        bar_satir = ctk.CTkFrame(ic, fg_color="transparent")
        bar_satir.pack(fill="x")
        renk = Renk.BASARI if oran < 1.0 else Renk.UYARI
        IlerlemeCubugu(
            bar_satir,
            etiket=f"Kalori: {kal:.0f} / {hedef_kal:.0f} kcal",
            oran=oran, renk=renk,
        ).pack(fill="x")

        # Makro grid
        izgara = ctk.CTkFrame(ic, fg_color="transparent")
        izgara.pack(fill="x", pady=(14, 0))
        for i in range(4):
            izgara.grid_columnconfigure(i, weight=1, uniform="m")

        protein = besl.toplam_protein if besl else 0.0
        karb = besl.toplam_karbonhidrat if besl else 0.0
        yag = besl.toplam_yag if besl else 0.0
        su = besl.su_litre if besl else 0.0

        kutular = [
            ("Protein", f"{protein:.0f}", "g", Renk.MOR),
            ("Karbonhidrat", f"{karb:.0f}", "g", Renk.UYARI),
            ("Yağ", f"{yag:.0f}", "g", Renk.SARI),
            ("Su", f"{su:.1f}", "L", Renk.IKINCIL),
        ]
        for i, (etk, dgr, brm, rnk) in enumerate(kutular):
            kt = ctk.CTkFrame(izgara, fg_color=Renk.YUZEY_2, corner_radius=8)
            kt.grid(row=0, column=i, sticky="we",
                    padx=(0 if i == 0 else 6, 0 if i == 3 else 6))
            ctk.CTkLabel(kt, text=etk, font=Font.KUCUK,
                         text_color=Renk.METIN_SILIK
                         ).pack(pady=(10, 0))
            ctk.CTkLabel(kt, text=f"{dgr} {brm}",
                         font=(Font.AILE, 18, "bold"),
                         text_color=rnk
                         ).pack(pady=(0, 10))
        return kart

    def _bugun_ogunleri(self) -> Kart:
        besl = self._bugun()
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=20, pady=16)
        ctk.CTkLabel(
            ic, text="🍽 Bugünkü Öğünler", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 8))

        if not besl or not besl.ogunler:
            ctk.CTkLabel(
                ic,
                text="Bugün için henüz öğün eklenmedi.\n"
                     "Sağ üstteki '➕ Yiyecek Ekle' ile başla.",
                font=Font.NORMAL, text_color=Renk.METIN_SILIK,
                justify="center",
            ).pack(pady=20)
            return kart

        for ogun in besl.ogunler:
            satir = ctk.CTkFrame(ic, fg_color=Renk.YUZEY_2, corner_radius=8)
            satir.pack(fill="x", pady=4)
            
            # Öğün Başlığı (Kahvaltı, Öğle vs.)
            ust = ctk.CTkFrame(satir, fg_color="transparent")
            ust.pack(fill="x", padx=12, pady=(8, 4))
            ctk.CTkLabel(
                ust, text=f"  {ogun.ad.capitalize()}",
                font=(Font.AILE, 13, "bold"), text_color=Renk.IKINCIL,
            ).pack(side="left")
            
            # Öğünü Komple Sil Butonu (Çöp Kutusu)
            sil_ogun_btn = ctk.CTkButton(
                ust, text="🗑️", width=28, height=28,
                fg_color="transparent", hover_color="#EF4444", text_color=Renk.METIN_SILIK,
                command=lambda o=ogun: self._ogun_sil(o)
            )
            sil_ogun_btn.pack(side="right", padx=(8, 0))

            # Öğün Makro Özeti
            ctk.CTkLabel(
                ust,
                text=f"P:{ogun.toplam_protein:.0f}  K:{ogun.toplam_karbonhidrat:.0f}  "
                     f"Y:{ogun.toplam_yag:.0f}  •  {ogun.toplam_kalori:.0f} kcal",
                font=Font.KUCUK, text_color=Renk.METIN_SILIK,
            ).pack(side="right")
            
            # Yiyecek Listesi
            for y in ogun.yiyecekler:
                y_frame = ctk.CTkFrame(satir, fg_color="transparent")
                y_frame.pack(fill="x", padx=12, pady=1)
                
                # İsimlendirme hatası burada düzeltildi!
                yiyecek_metni = f"    • {y.ad} ({y.miktar_g:.0f}g) — {y.kalori:.0f} kcal"
                
                ctk.CTkLabel(
                    y_frame, text=yiyecek_metni,
                    font=Font.KUCUK, text_color=Renk.METIN, anchor="w",
                ).pack(side="left")

                # Tekil Yiyecek Sil Butonu (Çarpı)
                sil_y_btn = ctk.CTkButton(
                    y_frame, text="✕", width=20, height=20,
                    fg_color="transparent", hover_color="#EF4444", text_color=Renk.METIN_SILIK,
                    command=lambda o=ogun, y_obj=y: self._yiyecek_sil(o, y_obj)
                )
                sil_y_btn.pack(side="right", padx=(0, 4))
                
            ctk.CTkLabel(satir, text="", height=6).pack()
        return kart

    def _gecmis(self) -> Kart:
        s = self.sporcu
        assert s is not None
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=20, pady=16)
        ctk.CTkLabel(
            ic, text="📅 Geçmiş Günler (son 14)", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 8))

        bugun_iso = date.today().isoformat()
        gecmis = [b for b in s.beslenmeler if b.tarih != bugun_iso][-14:]
        if not gecmis:
            ctk.CTkLabel(
                ic, text="Henüz geçmiş kayıt yok.",
                font=Font.NORMAL, text_color=Renk.METIN_SILIK,
            ).pack(pady=8)
            return kart

        for b in reversed(gecmis):
            satir = ctk.CTkFrame(ic, fg_color=Renk.YUZEY_2, corner_radius=6)
            satir.pack(fill="x", pady=2)
            ctk.CTkLabel(
                satir, text=b.tarih, font=(Font.AILE, 12, "bold"),
                text_color=Renk.METIN, anchor="w",
            ).pack(side="left", padx=10, pady=6)
            ctk.CTkLabel(
                satir, text=b.ozet().split("—", 1)[-1].strip(),
                font=Font.KUCUK, text_color=Renk.METIN_SILIK,
            ).pack(side="right", padx=10)
        return kart

    # ─── Eylemler ────────────────────────────────────────────
    def _yiyecek_ekle(self) -> None:
        d = YiyecekDialog(self)
        self.wait_window(d)
        if d.sonuc is None or self.sporcu is None:
            return
        besl = self._bugunu_olustur()
        ad = d.sonuc["ogun"]
        ogun = next((o for o in besl.ogunler if o.ad == ad), None)
        if ogun is None:
            ogun = Ogun(ad=ad)
            besl.ogun_ekle(ogun)
        ogun.yiyecek_ekle(Yiyecek(
            ad=d.sonuc["yiyecek"], miktar_g=d.sonuc["miktar"],
            protein=d.sonuc["protein"], karbonhidrat=d.sonuc["karb"],
            yag=d.sonuc["yag"], kalori=d.sonuc["kalori"],
        ))
        self.app.gam.xp_ver(self.sporcu, "beslenme_kaydi")
        self.app.gam.beslenme_sonrasi_kontrol(self.sporcu)
        self.app.kaydet()
        self.app.sidebar_yenile()
        self.yenile()

    def _su_ekle(self) -> None:
        d = SuDialog(self)
        self.wait_window(d)
        if d.sonuc is None:
            return
        besl = self._bugunu_olustur()
        besl.su_ekle(d.sonuc)
        self.app.kaydet()
        self.yenile()

    # YENİ EKLENEN SİLME FONKSİYONLARI
    def _yiyecek_sil(self, ogun: Ogun, yiyecek: Yiyecek) -> None:
        """Sadece belirli bir yiyeceği öğünden siler."""
        if yiyecek in ogun.yiyecekler:
            ogun.yiyecekler.remove(yiyecek)
            
        # Eğer yiyecek silindiğinde öğün tamamen boş kalırsa, o öğünü de sil
        if not ogun.yiyecekler:
            besl = self._bugun()
            if besl and ogun in besl.ogunler:
                besl.ogunler.remove(ogun)
                
        self.app.kaydet()
        self.app.sidebar_yenile()
        self.yenile()

    def _ogun_sil(self, ogun: Ogun) -> None:
        """Tüm öğünü içindeki yiyeceklerle birlikte toptan siler."""
        besl = self._bugun()
        if besl and ogun in besl.ogunler:
            besl.ogunler.remove(ogun)
            self.app.kaydet()
            self.app.sidebar_yenile()
            self.yenile()


# ════════════════════════════════════════════════════════════
class YiyecekDialog(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Yiyecek Ekle")
        self.geometry("440x640")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass
        self.sonuc: dict | None = None

        ctk.CTkLabel(self, text="🥗  Yiyecek Ekle",
                     font=Font.BASLIK, text_color=Renk.METIN
                     ).pack(pady=(20, 12))

        govde = ctk.CTkScrollableFrame(self, fg_color=Renk.ARKAPLAN)
        govde.pack(fill="both", expand=True, padx=24)

        self.ogun_v = ctk.StringVar(value="kahvalti")
        self._etk(govde, "Öğün")
        ctk.CTkSegmentedButton(
            govde, values=["kahvalti", "ogle", "aksam", "ara"],
            variable=self.ogun_v,
            font=Font.NORMAL, height=34,
            fg_color=Renk.YUZEY_2, selected_color=Renk.BIRINCIL,
            selected_hover_color=Renk.BIRINCIL_HOVER,
            unselected_color=Renk.YUZEY,
            unselected_hover_color=Renk.YUZEY_HOVER,
        ).pack(fill="x", padx=4)

        self.yiyecek_e = self._alan(govde, "Yiyecek adı", "Örn: Tavuk göğsü")
        self.miktar_e = self._alan(govde, "Miktar (g)", "150")
        self.protein_e = self._alan(govde, "Protein (g)", "30")
        self.karb_e = self._alan(govde, "Karbonhidrat (g)", "0")
        self.yag_e = self._alan(govde, "Yağ (g)", "5")
        self.kalori_e = self._alan(govde, "Kalori (boş = otomatik)", "")

        ctk.CTkLabel(
            govde,
            text="ℹ️  Kalori boş bırakılırsa: P×4 + K×4 + Y×9 ile hesaplanır.",
            font=Font.KUCUK, text_color=Renk.METIN_SILIK, wraplength=370,
        ).pack(fill="x", padx=4, pady=(8, 0))

        dgm = ctk.CTkFrame(self, fg_color="transparent")
        dgm.pack(fill="x", padx=24, pady=16)
        IkincilButon(dgm, text="İptal", width=110,
                     command=self._iptal).pack(side="right")
        BirincilButon(dgm, text="Ekle", width=120,
                      command=self._kaydet).pack(side="right", padx=(0, 8))

    def _etk(self, p, t):
        ctk.CTkLabel(p, text=t, font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(8, 4))

    def _alan(self, p, etk, ipucu=""):
        self._etk(p, etk)
        e = ctk.CTkEntry(
            p, font=Font.NORMAL, height=34,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text=ipucu,
        )
        e.pack(fill="x", padx=4)
        return e

    def _kaydet(self) -> None:
        try:
            ad = self.yiyecek_e.get().strip()
            
            # 1. KONTROL: Boş bırakılmış mı?
            if not ad:
                raise ValueError("Yiyecek adı boş bırakılamaz!")
                
            # 2. KONTROL: İçinde herhangi bir rakam (0-9) var mı?
            if any(karakter.isdigit() for karakter in ad):
                raise ValueError("Yiyecek adında rakam (0-9) bulunamaz!\nLütfen sadece harf kullanın (Örn: Elma, Tavuk).")

            protein = float(self.protein_e.get().replace(",", ".") or 0)
            karb = float(self.karb_e.get().replace(",", ".") or 0)
            yag = float(self.yag_e.get().replace(",", ".") or 0)
            kal_text = self.kalori_e.get().replace(",", ".").strip()
            kalori = float(kal_text) if kal_text else (
                protein * 4 + karb * 4 + yag * 9
            )
            self.sonuc = {
                "ogun": self.ogun_v.get(),
                "yiyecek": ad,
                "miktar": float(self.miktar_e.get().replace(",", ".") or 0),
                "protein": protein,
                "karb": karb,
                "yag": yag,
                "kalori": kalori,
            }
            self.destroy()
        except ValueError as e:
            BilgiKutusu(self, "Hatalı Giriş", str(e), tip="uyari").bekle()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()


# ════════════════════════════════════════════════════════════
class SuDialog(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Su Ekle")
        self.geometry("360x220")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass
        self.sonuc: float | None = None

        ctk.CTkLabel(self, text="💧", font=(Font.AILE, 36)
                     ).pack(pady=(16, 0))
        ctk.CTkLabel(self, text="Eklenecek su (litre)",
                     font=Font.NORMAL, text_color=Renk.METIN
                     ).pack(pady=(0, 8))
        self.e = ctk.CTkEntry(
            self, font=Font.NORMAL, height=36, width=200,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text="0.5",
            justify="center",
        )
        self.e.pack()

        dgm = ctk.CTkFrame(self, fg_color="transparent")
        dgm.pack(pady=16)
        IkincilButon(dgm, text="İptal", width=100,
                     command=self._iptal).pack(side="left", padx=4)
        BirincilButon(dgm, text="Ekle", width=100,
                      command=self._kaydet).pack(side="left", padx=4)

    def _kaydet(self) -> None:
        try:
            self.sonuc = float(self.e.get().replace(",", "."))
            self.destroy()
        except ValueError:
            BilgiKutusu(self, "Geçersiz", "Lütfen sayı gir.",
                        tip="uyari").bekle()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()