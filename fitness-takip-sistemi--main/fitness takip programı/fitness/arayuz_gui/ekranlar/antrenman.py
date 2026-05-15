"""Antrenman ekranı."""

from __future__ import annotations
from datetime import date

import customtkinter as ctk

from ...modeller import Antrenman, Set, Egzersiz
from ..tema import Renk, Font, Ikon
from ..bilesenler import (
    Kart, BirincilButon, IkincilButon, TehlikeButon,
    BilgiKutusu, OnayKutusu,
)
from .temel import TemelEkran


class AntrenmanEkrani(TemelEkran):
    BASLIK = "Antrenmanlar"
    ALT_BASLIK = "Tüm antrenman geçmişin ve egzersiz kütüphanesi"

    def olustur(self) -> None:
        BirincilButon(
            self.aksiyon_alani, text=f"{Ikon.EKLE}  Yeni Antrenman",
            command=self._yeni_antrenman, width=180,
        ).pack(side="right")

        # Sekmeler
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
        tab.add("Geçmiş")
        tab.add("Kütüphane")

        self._gecmisi_doldur(tab.tab("Geçmiş"))
        self._kutuphaneyi_doldur(tab.tab("Kütüphane"))

    # ─── Geçmiş ───────────────────────────────────────────────
    def _gecmisi_doldur(self, parent) -> None:
        s = self.sporcu
        assert s is not None
        if not s.antrenmanlar:
            ctk.CTkLabel(
                parent,
                text="Henüz antrenman yok.\n\n"
                     "Sağ üstteki '➕ Yeni Antrenman' butonuyla başlayabilirsin.",
                font=Font.NORMAL, text_color=Renk.METIN_SILIK,
                justify="center",
            ).pack(expand=True, pady=60)
            return

        for a in reversed(s.antrenmanlar):
            self._antrenman_karti(parent, a)

    def _antrenman_karti(self, parent, antrenman: Antrenman) -> None:
        s = self.sporcu
        assert s is not None
        kart = Kart(parent)
        kart.pack(fill="x", padx=12, pady=8)

        ic = ctk.CTkFrame(kart, fg_color="transparent")
        ic.pack(fill="x", padx=18, pady=14)

        ust = ctk.CTkFrame(ic, fg_color="transparent")
        ust.pack(fill="x")
        ctk.CTkLabel(
            ust, text=f"📅 {antrenman.tarih}",
            font=(Font.AILE, 14, "bold"), text_color=Renk.METIN, anchor="w",
        ).pack(side="left")

        kal = antrenman.yakilan_kalori(s.kilo_kg)
        ctk.CTkLabel(
            ust,
            text=f"🔥 {kal:.0f} kcal  •  📏 {antrenman.toplam_hacim:.0f} kg hacim  •  "
                 f"{antrenman.toplam_set} set",
            font=Font.KUCUK, text_color=Renk.METIN_SILIK, anchor="e",
        ).pack(side="right")

        TehlikeButon(
            ust, text="Sil", width=60, height=26,
            font=(Font.AILE, 11),
            command=lambda: self._sil(antrenman),
        ).pack(side="right", padx=(0, 8))

        # Egzersiz listesi
        for kayit in antrenman.kayitlar:
            satir = ctk.CTkFrame(ic, fg_color=Renk.YUZEY_2, corner_radius=6)
            satir.pack(fill="x", pady=3)
            ctk.CTkLabel(
                satir, text=f"  • {kayit.egzersiz.ad}",
                font=(Font.AILE, 12, "bold"),
                text_color=Renk.METIN, anchor="w",
            ).pack(side="left", padx=8, pady=6)
            set_metni = "  ".join(str(s) for s in kayit.setler)
            ctk.CTkLabel(
                satir, text=set_metni,
                font=Font.KUCUK, text_color=Renk.METIN_SILIK, anchor="e",
            ).pack(side="right", padx=8)

        if antrenman.notlar:
            ctk.CTkLabel(
                ic, text=f"📝 {antrenman.notlar}",
                font=Font.KUCUK, text_color=Renk.METIN_SILIK, anchor="w",
            ).pack(fill="x", pady=(6, 0))

    def _sil(self, antrenman: Antrenman) -> None:
        onay = OnayKutusu(
            self, "Antrenmanı Sil",
            f"{antrenman.tarih} tarihli antrenman silinsin mi?",
        ).cevap_al()
        if onay and self.sporcu is not None:
            self.sporcu.antrenmanlar.remove(antrenman)
            self.app.kaydet()
            self.yenile()

    # ─── Kütüphane ────────────────────────────────────────────
    def _kutuphaneyi_doldur(self, parent) -> None:
        ust = ctk.CTkFrame(parent, fg_color="transparent")
        ust.pack(fill="x", padx=12, pady=(8, 0))
        ctk.CTkLabel(
            ust,
            text=f"{len(self.app.kutuphane.tum_egzersizler())} egzersiz mevcut",
            font=Font.KUCUK, text_color=Renk.METIN_SILIK,
        ).pack(side="left")
        BirincilButon(
            ust, text=f"{Ikon.EKLE}  Egzersiz Ekle",
            command=self._egzersiz_ekle, width=160, height=32,
            font=(Font.AILE, 12, "bold"),
        ).pack(side="right")

        # Kategoriye göre grupla
        gruplar: dict[str, list[Egzersiz]] = {}
        for e in self.app.kutuphane.tum_egzersizler():
            gruplar.setdefault(e.kategori, []).append(e)

        for kategori, ezler in gruplar.items():
            kart = Kart(parent)
            kart.pack(fill="x", padx=12, pady=8)
            ic = ctk.CTkFrame(kart, fg_color="transparent")
            ic.pack(fill="x", padx=18, pady=14)
            ctk.CTkLabel(
                ic, text=kategori.upper(),
                font=(Font.AILE, 13, "bold"), text_color=Renk.IKINCIL, anchor="w",
            ).pack(fill="x", pady=(0, 8))
            for e in ezler:
                satir = ctk.CTkFrame(ic, fg_color=Renk.YUZEY_2, corner_radius=6)
                satir.pack(fill="x", pady=2)
                ctk.CTkLabel(
                    satir, text=f"  {e.ad}",
                    font=(Font.AILE, 12, "bold"),
                    text_color=Renk.METIN, anchor="w",
                ).pack(side="left", padx=8, pady=6)
                ctk.CTkLabel(
                    satir, text=f"{e.hedef_kas}  •  MET {e.met}",
                    font=Font.KUCUK, text_color=Renk.METIN_SILIK,
                ).pack(side="right", padx=12)

    def _egzersiz_ekle(self) -> None:
        d = EgzersizDialog(self)
        self.wait_window(d)
        if d.sonuc is None:
            return
        try:
            self.app.kutuphane.egzersiz_ekle(Egzersiz(**d.sonuc))
            BilgiKutusu(self, "Eklendi",
                        f"'{d.sonuc['ad']}' kütüphaneye eklendi.",
                        tip="basari").bekle()
            self.yenile()
        except ValueError as e:
            BilgiKutusu(self, "Hata", str(e), tip="hata").bekle()

    # ─── Yeni antrenman akışı ────────────────────────────────
    def _yeni_antrenman(self) -> None:
        d = AntrenmanOlusturDialog(self, self.app.kutuphane)
        self.wait_window(d)
        if d.sonuc is None or self.sporcu is None:
            return

        antrenman = Antrenman(tarih=d.sonuc["tarih"], notlar=d.sonuc["notlar"])
        for kayit in d.sonuc["kayitlar"]:
            antrenman.egzersiz_ekle(
                kayit["egzersiz"],
                [Set(t, a) for t, a in kayit["setler"]],
                sure_dakika=kayit["sure"],
            )
        self.sporcu.antrenman_ekle(antrenman)
        self.app.gam.xp_ver(self.sporcu, "antrenman")
        kazanilan = self.app.gam.antrenman_sonrasi_kontrol(self.sporcu)
        self.app.kaydet()

        mesaj = (
            f"✅ Antrenman kaydedildi.\n\n"
            f"🔥 Yakılan: ~{antrenman.yakilan_kalori(self.sporcu.kilo_kg):.0f} kcal\n"
            f"📏 Hacim: {antrenman.toplam_hacim:.0f} kg\n"
            f"✨ +{self.app.gam.XP_TABLOSU['antrenman']} XP  •  "
            f"🔥 Streak: {self.sporcu.streak}"
        )
        if kazanilan:
            mesaj += "\n\n🏆 Yeni rozet:\n"
            mesaj += "\n".join(
                f"  {self.app.gam.rozet_aciklamasi(r)}" for r in kazanilan
            )
        BilgiKutusu(self, "Başarılı", mesaj, tip="basari").bekle()
        self.app.sidebar_yenile()
        self.yenile()


# ════════════════════════════════════════════════════════════
class AntrenmanOlusturDialog(ctk.CTkToplevel):
    """Yeni antrenman ekleme — egzersiz ve set girişi."""

    def __init__(self, master, kutuphane):
        super().__init__(master)
        self.title("Yeni Antrenman")
        self.geometry("640x720")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass

        self.kutuphane = kutuphane
        self.kayitlar: list[dict] = []
        self.sonuc: dict | None = None

        # Başlık
        b = ctk.CTkFrame(self, fg_color=Renk.YUZEY, corner_radius=0, height=56)
        b.pack(fill="x")
        b.pack_propagate(False)
        ctk.CTkLabel(b, text="🏋️  Yeni Antrenman",
                     font=Font.BASLIK, text_color=Renk.METIN
                     ).pack(side="left", padx=20)

        # İçerik — meta alanlar
        ust = ctk.CTkFrame(self, fg_color=Renk.ARKAPLAN)
        ust.pack(fill="x", padx=16, pady=16)

        ctk.CTkLabel(ust, text="Tarih (YYYY-MM-DD)",
                     font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).grid(row=0, column=0, sticky="w", padx=4)
        self.tarih_e = ctk.CTkEntry(
            ust, font=Font.NORMAL, height=34, width=160,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN,
        )
        self.tarih_e.insert(0, date.today().isoformat())
        self.tarih_e.grid(row=1, column=0, sticky="w", padx=4, pady=(2, 0))

        ctk.CTkLabel(ust, text="Notlar (opsiyonel)",
                     font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).grid(row=0, column=1, sticky="w", padx=(16, 4))
        self.notlar_e = ctk.CTkEntry(
            ust, font=Font.NORMAL, height=34, width=380,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN,
        )
        self.notlar_e.grid(row=1, column=1, sticky="we",
                           padx=(16, 4), pady=(2, 0))
        ust.grid_columnconfigure(1, weight=1)

        # Egzersiz ekleme bloğu
        self.egz_bloklari = ctk.CTkScrollableFrame(
            self, fg_color=Renk.ARKAPLAN, height=380,
        )
        self.egz_bloklari.pack(fill="both", expand=True, padx=16)

        BirincilButon(
            self, text=f"{Ikon.EKLE}  Egzersiz Ekle",
            command=self._egzersiz_ekle_form, width=180,
        ).pack(pady=(8, 0))

        # Düğmeler
        dgm = ctk.CTkFrame(self, fg_color=Renk.YUZEY, corner_radius=0, height=64)
        dgm.pack(fill="x", side="bottom")
        dgm.pack_propagate(False)
        IkincilButon(dgm, text="İptal", width=110,
                     command=self._iptal).pack(side="right", padx=(0, 16), pady=14)
        BirincilButon(dgm, text="Antrenmanı Kaydet", width=180,
                      command=self._kaydet).pack(side="right", padx=(0, 8), pady=14)

    def _egzersiz_ekle_form(self) -> None:
        adlar = [e.ad for e in self.kutuphane.tum_egzersizler()]
        d = EgzersizSetDialog(self, adlar)
        self.wait_window(d)
        if d.sonuc is None:
            return
        egz = self.kutuphane.ada_gore_bul(d.sonuc["ad"])
        if not egz:
            return
        kayit = {
            "egzersiz": egz,
            "setler": d.sonuc["setler"],
            "sure": d.sonuc["sure"],
        }
        self.kayitlar.append(kayit)
        self._egz_listesini_yenile()

    def _egz_listesini_yenile(self) -> None:
        for c in self.egz_bloklari.winfo_children():
            c.destroy()
        if not self.kayitlar:
            ctk.CTkLabel(
                self.egz_bloklari,
                text="Henüz egzersiz eklenmedi.",
                font=Font.NORMAL, text_color=Renk.METIN_SILIK,
            ).pack(pady=40)
            return
        for i, k in enumerate(self.kayitlar):
            kart = Kart(self.egz_bloklari)
            kart.pack(fill="x", padx=4, pady=4)
            ic = ctk.CTkFrame(kart, fg_color="transparent")
            ic.pack(fill="x", padx=14, pady=10)
            ctk.CTkLabel(ic, text=k["egzersiz"].ad,
                         font=(Font.AILE, 13, "bold"),
                         text_color=Renk.METIN).pack(side="left")
            ctk.CTkLabel(
                ic,
                text=f"  {len(k['setler'])} set  •  {k['sure']} dk",
                font=Font.KUCUK, text_color=Renk.METIN_SILIK,
            ).pack(side="left", padx=(8, 0))
            ctk.CTkButton(
                ic, text="🗑", width=30, height=26,
                fg_color="transparent", hover_color=Renk.HATA,
                text_color=Renk.METIN_SILIK,
                command=lambda idx=i: self._sil(idx),
            ).pack(side="right")

    def _sil(self, idx: int) -> None:
        del self.kayitlar[idx]
        self._egz_listesini_yenile()

    def _kaydet(self) -> None:
        if not self.kayitlar:
            BilgiKutusu(self, "Eksik",
                        "En az bir egzersiz eklemelisin.",
                        tip="uyari").bekle()
            return
        try:
            tarih = self.tarih_e.get().strip() or date.today().isoformat()
            self.sonuc = {
                "tarih": tarih,
                "notlar": self.notlar_e.get().strip(),
                "kayitlar": self.kayitlar,
            }
            self.destroy()
        except Exception as e:
            BilgiKutusu(self, "Hata", str(e), tip="hata").bekle()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()


# ════════════════════════════════════════════════════════════
class EgzersizSetDialog(ctk.CTkToplevel):
    """Bir egzersiz seç ve setlerini gir."""

    def __init__(self, master, egzersiz_adlari: list[str]):
        super().__init__(master)
        self.title("Egzersiz & Setler")
        self.geometry("520x600")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass

        self.sonuc: dict | None = None
        self.set_satirlari: list[tuple[ctk.CTkEntry, ctk.CTkEntry]] = []

        ctk.CTkLabel(self, text="Egzersiz Seç",
                     font=Font.BASLIK, text_color=Renk.METIN
                     ).pack(pady=(20, 12))

        govde = ctk.CTkFrame(self, fg_color=Renk.ARKAPLAN)
        govde.pack(fill="both", expand=True, padx=24)

        ctk.CTkLabel(govde, text="Egzersiz",
                     font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(0, 4))
        self.egz_v = ctk.StringVar(value=egzersiz_adlari[0] if egzersiz_adlari else "")
        ctk.CTkOptionMenu(
            govde, values=egzersiz_adlari, variable=self.egz_v,
            font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, button_color=Renk.YUZEY_2,
            button_hover_color=Renk.YUZEY_HOVER,
            dropdown_fg_color=Renk.YUZEY, text_color=Renk.METIN,
        ).pack(fill="x", padx=4)

        ctk.CTkLabel(govde, text="Süre (dakika)",
                     font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(12, 4))
        self.sure_e = ctk.CTkEntry(
            govde, font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN,
        )
        self.sure_e.insert(0, "10")
        self.sure_e.pack(fill="x", padx=4)

        ctk.CTkLabel(govde, text="Setler (tekrar / ağırlık kg)",
                     font=(Font.AILE, 12, "bold"),
                     text_color=Renk.METIN, anchor="w"
                     ).pack(fill="x", padx=4, pady=(16, 4))
        self.set_alani = ctk.CTkScrollableFrame(
            govde, fg_color=Renk.YUZEY_2, height=220, corner_radius=8,
        )
        self.set_alani.pack(fill="x", padx=4)
        self._set_satiri_ekle()

        IkincilButon(govde, text=f"{Ikon.EKLE}  Set Ekle",
                     command=self._set_satiri_ekle, width=120, height=32,
                     font=(Font.AILE, 12)).pack(pady=(8, 0))

        # Düğmeler
        dgm = ctk.CTkFrame(self, fg_color="transparent")
        dgm.pack(fill="x", padx=24, pady=16)
        IkincilButon(dgm, text="İptal", width=110,
                     command=self._iptal).pack(side="right")
        BirincilButon(dgm, text="Ekle", width=120,
                      command=self._kaydet).pack(side="right", padx=(0, 8))

    def _set_satiri_ekle(self) -> None:
        satir = ctk.CTkFrame(self.set_alani, fg_color="transparent")
        satir.pack(fill="x", pady=3)
        ctk.CTkLabel(satir, text=f"Set {len(self.set_satirlari) + 1}",
                     font=Font.KUCUK, text_color=Renk.METIN_SILIK, width=50
                     ).pack(side="left", padx=4)
        e1 = ctk.CTkEntry(
            satir, placeholder_text="Tekrar (10)", font=Font.NORMAL,
            height=30, fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, width=120,
        )
        e1.pack(side="left", padx=4)
        e2 = ctk.CTkEntry(
            satir, placeholder_text="kg (60, 0=vücut)", font=Font.NORMAL,
            height=30, fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, width=120,
        )
        e2.pack(side="left", padx=4)
        self.set_satirlari.append((e1, e2))

    def _kaydet(self) -> None:
        try:
            setler = []
            for e1, e2 in self.set_satirlari:
                t = e1.get().strip()
                a = e2.get().strip().replace(",", ".") or "0"
                if not t:
                    continue
                setler.append((int(t), float(a)))
            if not setler:
                raise ValueError("En az 1 set gir")
            sure = int(self.sure_e.get().strip() or "10")
            self.sonuc = {"ad": self.egz_v.get(), "setler": setler, "sure": sure}
            self.destroy()
        except ValueError as e:
            BilgiKutusu(self, "Geçersiz", f"Lütfen sayı gir.\n({e})",
                        tip="uyari").bekle()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()


# ════════════════════════════════════════════════════════════
class EgzersizDialog(ctk.CTkToplevel):
    """Kütüphaneye yeni egzersiz ekle."""

    def __init__(self, master):
        super().__init__(master)
        self.title("Yeni Egzersiz")
        self.geometry("440x540")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass
        self.sonuc: dict | None = None

        ctk.CTkLabel(self, text="Yeni Egzersiz",
                     font=Font.BASLIK, text_color=Renk.METIN
                     ).pack(pady=(20, 12))

        govde = ctk.CTkScrollableFrame(self, fg_color=Renk.ARKAPLAN)
        govde.pack(fill="both", expand=True, padx=24)

        self.ad_e = self._alan(govde, "Ad", "Örn: Romanian Deadlift")

        self.kategori_v = ctk.StringVar(value="kuvvet")
        self._etk(govde, "Kategori")
        ctk.CTkOptionMenu(
            govde,
            values=list(Egzersiz.KATEGORILER),
            variable=self.kategori_v,
            font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, button_color=Renk.YUZEY_2,
            button_hover_color=Renk.YUZEY_HOVER,
            dropdown_fg_color=Renk.YUZEY, text_color=Renk.METIN,
        ).pack(fill="x", padx=4)

        self.kas_v = ctk.StringVar(value="tum_vucut")
        self._etk(govde, "Hedef Kas Grubu")
        ctk.CTkOptionMenu(
            govde,
            values=list(Egzersiz.KAS_GRUPLARI),
            variable=self.kas_v,
            font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, button_color=Renk.YUZEY_2,
            button_hover_color=Renk.YUZEY_HOVER,
            dropdown_fg_color=Renk.YUZEY, text_color=Renk.METIN,
        ).pack(fill="x", padx=4)

        self.aciklama_e = self._alan(govde, "Açıklama (opsiyonel)", "")
        self.met_e = self._alan(govde, "MET değeri", "6.0")

        dgm = ctk.CTkFrame(self, fg_color="transparent")
        dgm.pack(fill="x", padx=24, pady=16)
        IkincilButon(dgm, text="İptal", width=110,
                     command=self._iptal).pack(side="right")
        BirincilButon(dgm, text="Ekle", width=120,
                      command=self._kaydet).pack(side="right", padx=(0, 8))

    def _etk(self, p, t):
        ctk.CTkLabel(
            p, text=t, font=(Font.AILE, 12, "bold"),
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", padx=4, pady=(8, 4))

    def _alan(self, p, etk, ipucu=""):
        self._etk(p, etk)
        e = ctk.CTkEntry(
            p, font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text=ipucu,
        )
        e.pack(fill="x", padx=4)
        return e

    def _kaydet(self) -> None:
        try:
            ad = self.ad_e.get().strip()
            if not ad:
                raise ValueError("Ad zorunlu")
            self.sonuc = {
                "ad": ad,
                "kategori": self.kategori_v.get(),
                "hedef_kas": self.kas_v.get(),
                "aciklama": self.aciklama_e.get().strip(),
                "met": float(self.met_e.get().replace(",", ".") or "6.0"),
            }
            self.destroy()
        except ValueError as e:
            BilgiKutusu(self, "Geçersiz", str(e), tip="uyari").bekle()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()
