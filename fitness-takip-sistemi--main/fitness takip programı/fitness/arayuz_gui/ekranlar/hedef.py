"""Hedef ekranı."""

from __future__ import annotations

import customtkinter as ctk

from ...modeller import Hedef
from ..tema import Renk, Font, Ikon
from ..bilesenler import (
    Kart, BirincilButon, IkincilButon, TehlikeButon, BilgiKutusu,
    OnayKutusu, IlerlemeCubugu,
)
from .temel import TemelEkran


class HedefEkrani(TemelEkran):
    BASLIK = "Hedef"
    ALT_BASLIK = "Hedefini belirle, sistem sana özel öneriler sunsun"

    def olustur(self) -> None:
        s = self.sporcu
        assert s is not None

        if s.hedef:
            BirincilButon(
                self.aksiyon_alani, text=f"{Ikon.DUZENLE}  Hedefi Değiştir",
                command=self._hedef_belirle, width=180,
            ).pack(side="right", padx=(8, 0))
            self._mevcut_hedef_karti().pack(fill="x", pady=(0, 16))
        else:
            self._hedef_yok_karti().pack(fill="x", pady=(0, 16))

        # Öneriler her durumda gösterilir
        self._kalori_oneri_karti().pack(fill="x", pady=(0, 16))
        self._makro_oneri_karti().pack(fill="x", pady=(0, 16))
        self._antrenman_oneri_karti().pack(fill="x")

    def _hedef_yok_karti(self) -> Kart:
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(padx=24, pady=28)
        ctk.CTkLabel(ic, text="🎯", font=(Font.AILE, 48)
                     ).pack(pady=(0, 8))
        ctk.CTkLabel(
            ic, text="Henüz Hedef Yok",
            font=Font.BASLIK, text_color=Renk.METIN,
        ).pack()
        ctk.CTkLabel(
            ic,
            text="Kilo verme, kas kazanma veya formda kalma hedefi belirle.\n"
                 "Sistem sana özel kalori, makro ve antrenman önerileri sunsun.",
            font=Font.NORMAL, text_color=Renk.METIN_SILIK,
            justify="center",
        ).pack(pady=(8, 16))
        BirincilButon(
            ic, text="🎯  Hedef Belirle", command=self._hedef_belirle,
            width=200, height=42,
        ).pack()
        return kart

    def _mevcut_hedef_karti(self) -> Kart:
        s = self.sporcu
        assert s is not None and s.hedef is not None
        h = s.hedef
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=24, pady=20)

        tip_text = h.tip.replace("_", " ").title()
        renk_map = {
            "kilo_verme": Renk.HATA, "kas_kazanma": Renk.BASARI,
            "formda_kalma": Renk.IKINCIL,
        }
        ust = ctk.CTkFrame(ic, fg_color="transparent")
        ust.pack(fill="x")
        ctk.CTkLabel(ust, text="Aktif Hedef", font=Font.ALT_BASLIK,
                     text_color=Renk.METIN_SILIK
                     ).pack(side="left")
        TehlikeButon(
            ust, text="Hedefi Kaldır", width=140, height=30,
            font=(Font.AILE, 12),
            command=self._hedefi_kaldir,
        ).pack(side="right")

        ctk.CTkLabel(
            ic, text=tip_text, font=(Font.AILE, 22, "bold"),
            text_color=renk_map.get(h.tip, Renk.BIRINCIL), anchor="w",
        ).pack(fill="x", pady=(6, 12))

        # Kilo bilgisi
        izgara = ctk.CTkFrame(ic, fg_color="transparent")
        izgara.pack(fill="x", pady=(0, 16))
        for i in range(3):
            izgara.grid_columnconfigure(i, weight=1, uniform="h")
        for i, (etk, dgr) in enumerate([
            ("Başlangıç", f"{h.baslangic_kilo:.1f} kg"),
            ("Mevcut", f"{s.kilo_kg:.1f} kg"),
            ("Hedef", f"{h.hedef_kilo:.1f} kg"),
        ]):
            kt = ctk.CTkFrame(izgara, fg_color=Renk.YUZEY_2, corner_radius=8)
            kt.grid(row=0, column=i, sticky="we",
                    padx=(0 if i == 0 else 6, 0 if i == 2 else 6))
            ctk.CTkLabel(kt, text=etk, font=Font.KUCUK,
                         text_color=Renk.METIN_SILIK
                         ).pack(pady=(10, 2))
            ctk.CTkLabel(kt, text=dgr, font=(Font.AILE, 18, "bold"),
                         text_color=Renk.METIN
                         ).pack(pady=(0, 10))

        oran = h.ilerleme_yuzdesi(s.kilo_kg) / 100
        IlerlemeCubugu(
            ic, etiket=f"İlerleme  •  {h.sure_hafta} hafta plan",
            oran=oran, renk=Renk.BASARI,
        ).pack(fill="x")
        ctk.CTkLabel(
            ic,
            text=f"Hedef haftalık değişim: {h.haftalik_degisim:+.2f} kg",
            font=Font.KUCUK, text_color=Renk.METIN_SILIK, anchor="w",
        ).pack(fill="x", pady=(6, 0))
        return kart

    def _kalori_oneri_karti(self) -> Kart:
        s = self.sporcu
        assert s is not None
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=24, pady=18)
        ctk.CTkLabel(
            ic, text="📊 Kalori Önerisi", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x")
        for satir in self.app.oneri.kalori_onerisi(s).split("\n"):
            ctk.CTkLabel(
                ic, text=satir, font=Font.NORMAL,
                text_color=Renk.METIN, anchor="w",
            ).pack(fill="x", pady=2)
        return kart

    def _makro_oneri_karti(self) -> Kart:
        s = self.sporcu
        assert s is not None
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=24, pady=18)
        ctk.CTkLabel(
            ic, text="🥗 Makro Önerisi", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x")
        for satir in self.app.oneri.makro_onerisi(s).split("\n"):
            ctk.CTkLabel(
                ic, text=satir, font=Font.NORMAL,
                text_color=Renk.METIN, anchor="w",
            ).pack(fill="x", pady=2)
        return kart

    def _antrenman_oneri_karti(self) -> Kart:
        s = self.sporcu
        assert s is not None
        kart = Kart(self.govde)
        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=24, pady=18)
        ctk.CTkLabel(
            ic, text="🏋️ Antrenman Önerisi", font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 6))
        for satir in self.app.oneri.antrenman_onerisi(s).split("\n"):
            ctk.CTkLabel(
                ic, text=satir, font=Font.NORMAL,
                text_color=Renk.METIN, anchor="w",
            ).pack(fill="x", pady=1)
        return kart

    # ─── Eylemler ────────────────────────────────────────────
    def _hedef_belirle(self) -> None:
        s = self.sporcu
        assert s is not None
        d = HedefDialog(self, s.kilo_kg)
        self.wait_window(d)
        if d.sonuc is None:
            return
        try:
            s.hedef = Hedef(
                tip=d.sonuc["tip"],
                baslangic_kilo=s.kilo_kg,
                hedef_kilo=d.sonuc["hedef_kilo"],
                sure_hafta=d.sonuc["sure"],
            )
            kazanilan = self.app.gam.hedef_sonrasi_kontrol(s)
            self.app.gam.xp_ver(s, "hedef_belirleme")
            self.app.kaydet()
            mesaj = f"✅ Hedef belirlendi: {s.hedef}"
            if kazanilan:
                mesaj += "\n\n🏆 Yeni rozet:\n"
                mesaj += "\n".join(
                    f"  {self.app.gam.rozet_aciklamasi(r)}" for r in kazanilan
                )
            BilgiKutusu(self, "Başarılı", mesaj, tip="basari").bekle()
            self.app.sidebar_yenile()
            self.yenile()
        except ValueError as e:
            BilgiKutusu(self, "Hata", str(e), tip="hata").bekle()

    def _hedefi_kaldir(self) -> None:
        if OnayKutusu(self, "Hedefi Kaldır",
                      "Mevcut hedef silinsin mi?").cevap_al():
            assert self.sporcu is not None
            self.sporcu.hedef = None
            self.app.kaydet()
            self.yenile()


# ════════════════════════════════════════════════════════════
class HedefDialog(ctk.CTkToplevel):
    def __init__(self, master, mevcut_kilo: float):
        super().__init__(master)
        self.title("Hedef Belirle")
        self.geometry("440x440")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass
        self.sonuc: dict | None = None

        ctk.CTkLabel(self, text="🎯  Hedef Belirle",
                     font=Font.BASLIK, text_color=Renk.METIN
                     ).pack(pady=(20, 12))

        govde = ctk.CTkFrame(self, fg_color=Renk.ARKAPLAN)
        govde.pack(fill="both", expand=True, padx=24)

        ctk.CTkLabel(govde, text="Hedef Tipi",
                     font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(0, 4))
        self.tip_v = ctk.StringVar(value="kilo_verme")
        ctk.CTkSegmentedButton(
            govde, values=["kilo_verme", "kas_kazanma", "formda_kalma"],
            variable=self.tip_v,
            font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY_2, selected_color=Renk.BIRINCIL,
            selected_hover_color=Renk.BIRINCIL_HOVER,
            unselected_color=Renk.YUZEY,
            unselected_hover_color=Renk.YUZEY_HOVER,
        ).pack(fill="x", padx=4)

        ctk.CTkLabel(govde,
                     text=f"Mevcut kilo: {mevcut_kilo:.1f} kg",
                     font=Font.KUCUK, text_color=Renk.METIN_SILIK, anchor="w",
                     ).pack(fill="x", padx=4, pady=(12, 0))

        self._etk(govde, "Hedef Kilo (kg)")
        self.kilo_e = ctk.CTkEntry(
            govde, font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text="75",
        )
        self.kilo_e.pack(fill="x", padx=4)

        self._etk(govde, "Süre (hafta)")
        self.sure_e = ctk.CTkEntry(
            govde, font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text="12",
        )
        self.sure_e.insert(0, "12")
        self.sure_e.pack(fill="x", padx=4)

        dgm = ctk.CTkFrame(self, fg_color="transparent")
        dgm.pack(fill="x", padx=24, pady=20)
        IkincilButon(dgm, text="İptal", width=110,
                     command=self._iptal).pack(side="right")
        BirincilButon(dgm, text="Hedefi Kaydet", width=160,
                      command=self._kaydet).pack(side="right", padx=(0, 8))

    def _etk(self, p, t):
        ctk.CTkLabel(p, text=t, font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(8, 4))

    def _kaydet(self) -> None:
        try:
            self.sonuc = {
                "tip": self.tip_v.get(),
                "hedef_kilo": float(self.kilo_e.get().replace(",", ".")),
                "sure": int(self.sure_e.get()),
            }
            self.destroy()
        except ValueError as e:
            BilgiKutusu(self, "Geçersiz",
                        f"Lütfen geçerli sayılar gir.\n({e})",
                        tip="uyari").bekle()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()
