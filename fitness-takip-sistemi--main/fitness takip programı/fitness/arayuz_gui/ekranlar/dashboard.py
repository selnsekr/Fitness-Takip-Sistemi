"""Dashboard — ana özet ekranı."""

from __future__ import annotations
from datetime import date

import customtkinter as ctk

from ..tema import Renk, Font, Ikon
from ..bilesenler import (
    Kart, MetrikKart, BirincilButon, IkincilButon, IlerlemeCubugu,
)
from .temel import TemelEkran


class DashboardEkrani(TemelEkran):
    BASLIK = "Dashboard"
    ALT_BASLIK = "Hızlı genel bakış ve günlük özet"

    def olustur(self) -> None:
        s = self.sporcu
        assert s is not None

        # ─── Üst metrik kartları ──────────────────────────────
        metrik_satir = ctk.CTkFrame(self.govde, fg_color="transparent")
        metrik_satir.pack(fill="x", pady=(0, 16))
        for i in range(4):
            metrik_satir.grid_columnconfigure(i, weight=1, uniform="m")

        MetrikKart(
            metrik_satir, baslik="BMI", deger=str(s.bmi()),
            birim=s.bmi_kategori(), ikon="📏",
            renk=self._bmi_renk(s.bmi()),
            height=92,
        ).grid(row=0, column=0, sticky="nswe", padx=(0, 8))

        MetrikKart(
            metrik_satir, baslik="BMR", deger=f"{s.bmr():.0f}",
            birim="kcal", ikon="🔥", renk=Renk.UYARI, height=92,
        ).grid(row=0, column=1, sticky="nswe", padx=8)

        MetrikKart(
            metrik_satir, baslik="Günlük Kalori",
            deger=f"{s.gunluk_kalori_ihtiyaci():.0f}",
            birim="kcal", ikon="⚡", renk=Renk.IKINCIL, height=92,
        ).grid(row=0, column=2, sticky="nswe", padx=8)

        MetrikKart(
            metrik_satir, baslik="Hedef Kalori",
            deger=f"{s.hedef_kalori():.0f}",
            birim="kcal", ikon="🎯", renk=Renk.MOR, height=92,
        ).grid(row=0, column=3, sticky="nswe", padx=(8, 0))

        # ─── İkinci satır — gamification + hedef ──────────────
        ikinci = ctk.CTkFrame(self.govde, fg_color="transparent")
        ikinci.pack(fill="x", pady=(0, 16))
        ikinci.grid_columnconfigure(0, weight=1, uniform="x")
        ikinci.grid_columnconfigure(1, weight=1, uniform="x")

        self._gamification_karti(ikinci).grid(
            row=0, column=0, sticky="nswe", padx=(0, 8),
        )
        self._hedef_karti(ikinci).grid(
            row=0, column=1, sticky="nswe", padx=(8, 0),
        )

        # ─── Bugünün özeti ────────────────────────────────────
        bugun = self._bugun_karti()
        bugun.pack(fill="x", pady=(0, 16))

        # ─── Hızlı eylemler ───────────────────────────────────
        eylemler = self._hizli_eylemler()
        eylemler.pack(fill="x", pady=(0, 16))

        # ─── Öneri kartı ──────────────────────────────────────
        self._oneri_karti().pack(fill="x")

    # ─── Kartlar ──────────────────────────────────────────────
    def _gamification_karti(self, parent) -> Kart:
        s = self.sporcu
        assert s is not None
        kart = Kart(parent)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="both", expand=True, padx=18, pady=16)

        ust = ctk.CTkFrame(ic, fg_color="transparent")
        ust.pack(fill="x")
        ctk.CTkLabel(
            ust, text="İlerleme", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(side="left")
        ctk.CTkLabel(
            ust, text=f"{Ikon.YILDIZ} Seviye {s.seviye}",
            font=(Font.AILE, 14, "bold"),
            text_color=Renk.SARI, anchor="e",
        ).pack(side="right")

        # XP barı
        sonraki = self.app.gam.XP_SEVIYE_ESIK * s.seviye
        bu_min = self.app.gam.XP_SEVIYE_ESIK * (s.seviye - 1)
        oran = (s.xp - bu_min) / max(1, sonraki - bu_min)
        IlerlemeCubugu(
            ic, etiket=f"XP: {s.xp} / {sonraki}",
            oran=oran, renk=Renk.IKINCIL,
        ).pack(fill="x", pady=(12, 14))

        # Streak + rozet sayısı
        alt = ctk.CTkFrame(ic, fg_color="transparent")
        alt.pack(fill="x")
        for i, (ikon, deger, etiket, renk) in enumerate([
            (Ikon.ATES, str(s.streak), "Gün streak", Renk.UYARI),
            (Ikon.ROZET, str(len(s.rozetler)), "Rozet", Renk.SARI),
            (Ikon.ANTRENMAN, str(len(s.antrenmanlar)), "Antrenman", Renk.BIRINCIL),
        ]):
            kutu = ctk.CTkFrame(
                alt, fg_color=Renk.YUZEY_2, corner_radius=8,
            )
            kutu.grid(row=0, column=i, sticky="we", padx=(0 if i == 0 else 6, 0))
            alt.grid_columnconfigure(i, weight=1, uniform="g")
            ctk.CTkLabel(
                kutu, text=ikon, font=(Font.AILE, 18),
            ).pack(pady=(8, 0))
            ctk.CTkLabel(
                kutu, text=deger, font=(Font.AILE, 18, "bold"),
                text_color=renk,
            ).pack()
            ctk.CTkLabel(
                kutu, text=etiket, font=Font.KUCUK,
                text_color=Renk.METIN_SILIK,
            ).pack(pady=(0, 8))
        return kart

    def _hedef_karti(self, parent) -> Kart:
        s = self.sporcu
        assert s is not None
        kart = Kart(parent)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="both", expand=True, padx=18, pady=16)

        ctk.CTkLabel(
            ic, text="Hedef", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x")

        if s.hedef:
            tip_text = s.hedef.tip.replace("_", " ").title()
            ctk.CTkLabel(
                ic, text=tip_text, font=(Font.AILE, 16, "bold"),
                text_color=Renk.IKINCIL, anchor="w",
            ).pack(fill="x", pady=(8, 4))

            satir = ctk.CTkFrame(ic, fg_color="transparent")
            satir.pack(fill="x")
            ctk.CTkLabel(
                satir, text=f"{s.hedef.baslangic_kilo:.1f} kg",
                font=Font.NORMAL, text_color=Renk.METIN_SILIK,
            ).pack(side="left")
            ctk.CTkLabel(
                satir, text="→", font=(Font.AILE, 14, "bold"),
                text_color=Renk.METIN_SILIK,
            ).pack(side="left", padx=8)
            ctk.CTkLabel(
                satir, text=f"{s.hedef.hedef_kilo:.1f} kg",
                font=(Font.AILE, 14, "bold"), text_color=Renk.METIN,
            ).pack(side="left")
            ctk.CTkLabel(
                satir, text=f"  ({s.hedef.sure_hafta} hafta)",
                font=Font.KUCUK, text_color=Renk.METIN_SILIK,
            ).pack(side="left")

            oran = s.hedef.ilerleme_yuzdesi(s.kilo_kg) / 100
            IlerlemeCubugu(
                ic, etiket="İlerleme", oran=oran, renk=Renk.BASARI,
            ).pack(fill="x", pady=(12, 6))

            ctk.CTkLabel(
                ic, text=f"Mevcut: {s.kilo_kg:.1f} kg  •  "
                        f"Haftalık hedef: {s.hedef.haftalik_degisim:+.2f} kg",
                font=Font.KUCUK, text_color=Renk.METIN_SILIK, anchor="w",
            ).pack(fill="x")
        else:
            ctk.CTkLabel(
                ic, text="🎯", font=(Font.AILE, 36),
            ).pack(pady=(12, 4))
            ctk.CTkLabel(
                ic, text="Henüz hedef belirlemedin",
                font=Font.NORMAL, text_color=Renk.METIN_SILIK,
            ).pack()
            BirincilButon(
                ic, text="Hedef Belirle",
                command=lambda: self.app.ekran_goster("hedef"),
                width=140,
            ).pack(pady=12)
        return kart

    def _bugun_karti(self) -> Kart:
        s = self.sporcu
        assert s is not None
        bugun = date.today().isoformat()

        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="both", expand=True, padx=20, pady=16)

        ctk.CTkLabel(
            ic, text=f"📅 Bugün — {bugun}", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 12))

        ant_listesi = [a for a in s.antrenmanlar if a.tarih == bugun]
        besl = next((b for b in s.beslenmeler if b.tarih == bugun), None)

        izgara = ctk.CTkFrame(ic, fg_color="transparent")
        izgara.pack(fill="x")
        for i in range(3):
            izgara.grid_columnconfigure(i, weight=1, uniform="b")

        # Antrenman
        a_kutu = ctk.CTkFrame(izgara, fg_color=Renk.YUZEY_2, corner_radius=8)
        a_kutu.grid(row=0, column=0, sticky="nswe", padx=(0, 6), pady=2)
        ctk.CTkLabel(a_kutu, text=Ikon.ANTRENMAN, font=(Font.AILE, 22)
                     ).pack(pady=(12, 0))
        if ant_listesi:
            kal = sum(a.yakilan_kalori(s.kilo_kg) for a in ant_listesi)
            ctk.CTkLabel(a_kutu, text=f"{len(ant_listesi)} antrenman",
                         font=(Font.AILE, 14, "bold"),
                         text_color=Renk.BASARI).pack()
            ctk.CTkLabel(a_kutu, text=f"~{kal:.0f} kcal yakıldı",
                         font=Font.KUCUK,
                         text_color=Renk.METIN_SILIK).pack(pady=(0, 12))
        else:
            ctk.CTkLabel(a_kutu, text="Bugün antrenman yok",
                         font=Font.NORMAL, text_color=Renk.METIN_SILIK
                         ).pack(pady=(2, 12))

        # Beslenme
        b_kutu = ctk.CTkFrame(izgara, fg_color=Renk.YUZEY_2, corner_radius=8)
        b_kutu.grid(row=0, column=1, sticky="nswe", padx=6, pady=2)
        ctk.CTkLabel(b_kutu, text=Ikon.BESLENME, font=(Font.AILE, 22)
                     ).pack(pady=(12, 0))
        if besl:
            ctk.CTkLabel(b_kutu, text=f"{besl.toplam_kalori:.0f} kcal",
                         font=(Font.AILE, 14, "bold"),
                         text_color=Renk.BASARI).pack()
            hedef_kal = s.hedef_kalori()
            fark = besl.toplam_kalori - hedef_kal
            renk = Renk.BASARI if abs(fark) < hedef_kal * 0.1 else Renk.UYARI
            ctk.CTkLabel(b_kutu, text=f"Hedef'ten: {fark:+.0f}",
                         font=Font.KUCUK, text_color=renk
                         ).pack(pady=(0, 12))
        else:
            ctk.CTkLabel(b_kutu, text="Beslenme kaydı yok",
                         font=Font.NORMAL, text_color=Renk.METIN_SILIK
                         ).pack(pady=(2, 12))

        # Su
        su_kutu = ctk.CTkFrame(izgara, fg_color=Renk.YUZEY_2, corner_radius=8)
        su_kutu.grid(row=0, column=2, sticky="nswe", padx=(6, 0), pady=2)
        ctk.CTkLabel(su_kutu, text="💧", font=(Font.AILE, 22)
                     ).pack(pady=(12, 0))
        su = besl.su_litre if besl else 0.0
        renk = Renk.BASARI if su >= 2.5 else Renk.IKINCIL
        ctk.CTkLabel(su_kutu, text=f"{su:.1f} L",
                     font=(Font.AILE, 14, "bold"),
                     text_color=renk).pack()
        ctk.CTkLabel(su_kutu, text="içilen su",
                     font=Font.KUCUK,
                     text_color=Renk.METIN_SILIK).pack(pady=(0, 12))
        return kart

    def _hizli_eylemler(self) -> Kart:
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="both", expand=True, padx=20, pady=16)
        ctk.CTkLabel(
            ic, text="⚡ Hızlı Eylemler", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 10))

        satir = ctk.CTkFrame(ic, fg_color="transparent")
        satir.pack(fill="x")
        eylemler = [
            ("🏋️  Antrenman Ekle", lambda: self.app.ekran_goster("antrenman")),
            ("🥗  Öğün Ekle", lambda: self.app.ekran_goster("beslenme")),
            ("⚖️  Tartım", lambda: self.app.ekran_goster("takip")),
            ("📊  Analiz", lambda: self.app.ekran_goster("analiz")),
        ]
        for i, (etiket, kmt) in enumerate(eylemler):
            satir.grid_columnconfigure(i, weight=1, uniform="e")
            IkincilButon(
                satir, text=etiket, command=kmt, height=44,
            ).grid(row=0, column=i, sticky="we",
                    padx=(0 if i == 0 else 6, 0 if i == 3 else 6))
        return kart

    def _oneri_karti(self) -> Kart:
        s = self.sporcu
        assert s is not None
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="both", expand=True, padx=20, pady=16)
        ctk.CTkLabel(
            ic, text="💡 Bugün için Öneri", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 8))
        metin = self.app.oneri.gunluk_oneri(s)
        for satir in metin.split("\n"):
            ctk.CTkLabel(
                ic, text=satir, font=Font.NORMAL,
                text_color=Renk.METIN, anchor="w",
            ).pack(fill="x", pady=2)
        return kart

    @staticmethod
    def _bmi_renk(bmi: float) -> str:
        if bmi < 18.5: return Renk.IKINCIL
        if bmi < 25:   return Renk.BASARI
        if bmi < 30:   return Renk.UYARI
        return Renk.HATA
