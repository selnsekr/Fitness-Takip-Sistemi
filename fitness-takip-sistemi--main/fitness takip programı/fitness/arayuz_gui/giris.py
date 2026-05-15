"""Giriş / Yeni hesap ekranı."""

from __future__ import annotations
from typing import Callable

import customtkinter as ctk

from ..modeller import Sporcu
from ..servisler import VeriYoneticisi
from .tema import Renk, Font, KOSE_YARICAP
from .bilesenler import (
    Kart, BirincilButon, IkincilButon, BilgiKutusu, OnayKutusu,
)


class GirisCercevesi(ctk.CTkFrame):
    """Sporcu seçimi / yeni kayıt ekranı."""

    def __init__(
        self,
        master,
        veri: VeriYoneticisi,
        giris_yapildi: Callable[[Sporcu], None],
    ):
        super().__init__(master, fg_color=Renk.ARKAPLAN)
        self.veri = veri
        self.giris_yapildi = giris_yapildi

        merkez = ctk.CTkFrame(self, fg_color="transparent")
        merkez.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            merkez, text="🏋️", font=(Font.AILE, 56),
        ).pack(pady=(0, 8))
        ctk.CTkLabel(
            merkez, text="FITNESS TAKİP",
            font=(Font.AILE, 28, "bold"),
            text_color=Renk.METIN,
        ).pack()
        ctk.CTkLabel(
            merkez, text="Sağlıklı yaşam için akıllı takip",
            font=Font.NORMAL, text_color=Renk.METIN_SILIK,
        ).pack(pady=(0, 24))

        self.kart = Kart(merkez, width=420)
        self.kart.pack(padx=20)

        ic = ctk.CTkFrame(self.kart, fg_color="transparent")
        ic.pack(padx=28, pady=24, fill="both", expand=True)

        ctk.CTkLabel(
            ic, text="Hoş Geldin", font=Font.BASLIK,
            text_color=Renk.METIN,
        ).pack(anchor="w")
        ctk.CTkLabel(
            ic, text="Devam etmek için bir hesap seç ya da yeni hesap oluştur.",
            font=Font.KUCUK, text_color=Renk.METIN_SILIK,
            wraplength=360, justify="left",
        ).pack(anchor="w", pady=(2, 18))

        # Hesap seçici
        ctk.CTkLabel(
            ic, text="Mevcut hesaplar",
            font=(Font.AILE, 12, "bold"),
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x")

        self.liste_cerceve = ctk.CTkScrollableFrame(
            ic, fg_color=Renk.YUZEY_2, height=200, corner_radius=8,
        )
        self.liste_cerceve.pack(fill="x", pady=(6, 16))

        BirincilButon(
            ic, text="➕  Yeni Hesap Oluştur",
            command=self._yeni_hesap_ac,
        ).pack(fill="x")

        self._listeyi_yenile()

    def _listeyi_yenile(self) -> None:
        for child in self.liste_cerceve.winfo_children():
            child.destroy()

        sporcular = self.veri.tum_sporcular()
        if not sporcular:
            ctk.CTkLabel(
                self.liste_cerceve,
                text="Henüz hesap yok.\nAşağıdan yeni hesap oluştur.",
                font=Font.KUCUK, text_color=Renk.METIN_SILIK,
                justify="center",
            ).pack(expand=True, pady=40)
            return

        for sp in sporcular:
            self._sporcu_satiri(sp)

    def _sporcu_satiri(self, sporcu: Sporcu) -> None:
        cerceve = ctk.CTkFrame(
            self.liste_cerceve, fg_color=Renk.YUZEY,
            corner_radius=8, height=58,
        )
        cerceve.pack(fill="x", padx=4, pady=3)
        cerceve.pack_propagate(False)

        # Avatar (baş harf)
        bash_harf = (sporcu.ad[:1] or "?").upper()
        avatar = ctk.CTkLabel(
            cerceve, text=bash_harf,
            font=(Font.AILE, 18, "bold"),
            text_color="#ffffff", width=42, height=42,
            fg_color=Renk.BIRINCIL, corner_radius=21,
        )
        avatar.pack(side="left", padx=(10, 12), pady=8)

        bilgi = ctk.CTkFrame(cerceve, fg_color="transparent")
        bilgi.pack(side="left", fill="both", expand=True)
        ctk.CTkLabel(
            bilgi, text=sporcu.ad, font=(Font.AILE, 13, "bold"),
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(8, 0))
        ctk.CTkLabel(
            bilgi,
            text=f"@{sporcu.kullanici_adi} • Lv {sporcu.seviye} • {sporcu.xp} XP",
            font=Font.KUCUK, text_color=Renk.METIN_SILIK, anchor="w",
        ).pack(fill="x")

        ctk.CTkButton(
            cerceve, text="Gir", width=58, height=28,
            font=(Font.AILE, 11, "bold"),
            fg_color=Renk.BIRINCIL, hover_color=Renk.BIRINCIL_HOVER,
            corner_radius=6,
            command=lambda s=sporcu: self.giris_yapildi(s),
        ).pack(side="right", padx=8)
        ctk.CTkButton(
            cerceve, text="🗑", width=32, height=28,
            font=(Font.AILE, 11),
            fg_color="transparent", hover_color=Renk.HATA,
            text_color=Renk.METIN_SILIK, corner_radius=6,
            command=lambda s=sporcu: self._sil(s),
        ).pack(side="right")

    def _sil(self, sporcu: Sporcu) -> None:
        onay = OnayKutusu(
            self, "Hesabı Sil",
            f"'{sporcu.ad}' hesabı ve tüm verileri silinecek. Emin misin?",
        ).cevap_al()
        if onay:
            self.veri.sporcu_sil(sporcu.kullanici_adi)
            self._listeyi_yenile()

    def _yeni_hesap_ac(self) -> None:
        dialog = YeniHesapDialog(self)
        self.wait_window(dialog)
        if dialog.sonuc is None:
            return
        d = dialog.sonuc
        try:
            sporcu = Sporcu(
                kullanici_adi=d["kullanici_adi"],
                ad=d["ad"],
                yas=d["yas"],
                cinsiyet=d["cinsiyet"],
                boy_cm=d["boy"],
                kilo_kg=d["kilo"],
                aktivite_seviyesi=d["aktivite"],
            )
            self.veri.sporcu_ekle(sporcu)
            sporcu.kilo_kaydet(d["kilo"])
            self.veri.kaydet()
            BilgiKutusu(
                self, "Başarılı",
                f"'{sporcu.ad}' hesabı oluşturuldu!", tip="basari",
            ).bekle()
            self._listeyi_yenile()
        except ValueError as e:
            BilgiKutusu(self, "Hata", str(e), tip="hata").bekle()


# ════════════════════════════════════════════════════════════
class YeniHesapDialog(ctk.CTkToplevel):
    """Yeni sporcu kayıt formu."""

    def __init__(self, master):
        super().__init__(master)
        self.title("Yeni Hesap")
        self.geometry("460x620")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.resizable(False, False)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass

        self.sonuc: dict | None = None

        # Başlık
        ctk.CTkLabel(
            self, text="Yeni Hesap Oluştur", font=Font.BASLIK,
            text_color=Renk.METIN,
        ).pack(pady=(20, 4))
        ctk.CTkLabel(
            self, text="Bilgilerini doldur — istediğin zaman güncelleyebilirsin.",
            font=Font.KUCUK, text_color=Renk.METIN_SILIK,
        ).pack(pady=(0, 16))

        govde = ctk.CTkScrollableFrame(self, fg_color=Renk.ARKAPLAN)
        govde.pack(fill="both", expand=True, padx=24)

        self.kullanici_adi_e = self._alan(govde, "Kullanıcı adı", "ali_yilmaz")
        self.ad_e = self._alan(govde, "Ad Soyad", "Ali Yılmaz")
        self.yas_e = self._alan(govde, "Yaş", "28")

        self.cinsiyet_v = ctk.StringVar(value="erkek")
        self._etiket(govde, "Cinsiyet")
        cins_cer = ctk.CTkFrame(govde, fg_color="transparent")
        cins_cer.pack(fill="x", padx=4)
        ctk.CTkSegmentedButton(
            cins_cer, values=["erkek", "kadin"],
            variable=self.cinsiyet_v,
            font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY_2, selected_color=Renk.BIRINCIL,
            selected_hover_color=Renk.BIRINCIL_HOVER,
            unselected_color=Renk.YUZEY,
            unselected_hover_color=Renk.YUZEY_HOVER,
        ).pack(fill="x")

        self.boy_e = self._alan(govde, "Boy (cm)", "175")
        self.kilo_e = self._alan(govde, "Kilo (kg)", "70")

        self.aktivite_v = ctk.StringVar(value="orta")
        self._etiket(govde, "Aktivite Seviyesi")
        ctk.CTkOptionMenu(
            govde, values=["sedanter", "hafif", "orta", "yuksek", "ekstrem"],
            variable=self.aktivite_v, height=36, font=Font.NORMAL,
            fg_color=Renk.YUZEY, button_color=Renk.YUZEY_2,
            button_hover_color=Renk.YUZEY_HOVER,
            dropdown_fg_color=Renk.YUZEY, text_color=Renk.METIN,
        ).pack(fill="x", padx=4, pady=(0, 12))

        # Düğmeler
        dugmeler = ctk.CTkFrame(self, fg_color="transparent")
        dugmeler.pack(fill="x", padx=24, pady=16)
        IkincilButon(
            dugmeler, text="İptal", width=120,
            command=self._iptal,
        ).pack(side="right")
        BirincilButon(
            dugmeler, text="Hesap Oluştur", width=160,
            command=self._kaydet,
        ).pack(side="right", padx=(0, 8))

    def _etiket(self, parent, metin):
        ctk.CTkLabel(
            parent, text=metin, font=(Font.AILE, 12, "bold"),
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", padx=4, pady=(8, 4))

    def _alan(self, parent, etiket, ipucu=""):
        self._etiket(parent, etiket)
        e = ctk.CTkEntry(
            parent, font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text=ipucu,
        )
        e.pack(fill="x", padx=4)
        return e

    def _kaydet(self) -> None:
        try:
            kul = self.kullanici_adi_e.get().strip()
            ad = self.ad_e.get().strip()
            if not kul or not ad:
                raise ValueError("Kullanıcı adı ve ad zorunludur")
            self.sonuc = {
                "kullanici_adi": kul,
                "ad": ad,
                "yas": int(self.yas_e.get()),
                "cinsiyet": self.cinsiyet_v.get(),
                "boy": float(self.boy_e.get().replace(",", ".")),
                "kilo": float(self.kilo_e.get().replace(",", ".")),
                "aktivite": self.aktivite_v.get(),
            }
            self.destroy()
        except ValueError as e:
            BilgiKutusu(
                self, "Eksik Bilgi",
                f"Lütfen tüm alanları doğru doldurun.\n({e})",
                tip="uyari",
            ).bekle()

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()
