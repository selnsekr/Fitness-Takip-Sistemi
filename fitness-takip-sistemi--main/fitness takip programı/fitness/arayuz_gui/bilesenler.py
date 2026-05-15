"""Yeniden kullanılabilir UI bileşenleri."""

from __future__ import annotations
from typing import Callable

import customtkinter as ctk

from .tema import Renk, Font, KOSE_YARICAP, KOSE_YARICAP_KUCUK


# ════════════════════════════════════════════════════════════
class Kart(ctk.CTkFrame):
    """Yuvarlak köşeli, dolgulu içerik kartı."""

    def __init__(self, master, **kwargs):
        kwargs.setdefault("fg_color", Renk.YUZEY)
        kwargs.setdefault("corner_radius", KOSE_YARICAP)
        kwargs.setdefault("border_width", 1)
        kwargs.setdefault("border_color", Renk.KENARLIK)
        super().__init__(master, **kwargs)


# ════════════════════════════════════════════════════════════
class MetrikKart(ctk.CTkFrame):
    """Tek bir istatistik gösteren kart (örn: BMI, BMR)."""

    def __init__(
        self,
        master,
        baslik: str,
        deger: str,
        birim: str = "",
        ikon: str = "",
        renk: str = Renk.BIRINCIL,
        **kwargs,
    ):
        super().__init__(
            master,
            fg_color=Renk.YUZEY,
            corner_radius=KOSE_YARICAP,
            border_width=1,
            border_color=Renk.KENARLIK,
            **kwargs,
        )

        # Renkli sol şerit
        serit = ctk.CTkFrame(self, fg_color=renk, width=4, corner_radius=2)
        serit.pack(side="left", fill="y", padx=(8, 0), pady=12)

        ic = ctk.CTkFrame(self, fg_color="transparent")
        ic.pack(side="left", fill="both", expand=True, padx=14, pady=12)

        ust = ctk.CTkFrame(ic, fg_color="transparent")
        ust.pack(fill="x", anchor="w")
        if ikon:
            ctk.CTkLabel(ust, text=ikon, font=(Font.AILE, 16),
                         text_color=Renk.METIN_SILIK).pack(side="left")
        ctk.CTkLabel(
            ust, text=f"  {baslik}",
            font=Font.METRIK_ETIKET,
            text_color=Renk.METIN_SILIK,
        ).pack(side="left")

        deger_satir = ctk.CTkFrame(ic, fg_color="transparent")
        deger_satir.pack(fill="x", anchor="w", pady=(4, 0))
        self.deger_label = ctk.CTkLabel(
            deger_satir, text=deger, font=Font.METRIK_DEGER,
            text_color=Renk.METIN,
        )
        self.deger_label.pack(side="left")
        if birim:
            ctk.CTkLabel(
                deger_satir, text=f" {birim}",
                font=(Font.AILE, 12), text_color=Renk.METIN_SILIK,
            ).pack(side="left", anchor="s", pady=(0, 4))

    def deger_guncelle(self, yeni_deger: str) -> None:
        self.deger_label.configure(text=yeni_deger)


# ════════════════════════════════════════════════════════════
class BirincilButon(ctk.CTkButton):
    """Vurgulu birincil aksiyon butonu."""

    def __init__(self, master, **kwargs):
        kwargs.setdefault("fg_color", Renk.BIRINCIL)
        kwargs.setdefault("hover_color", Renk.BIRINCIL_HOVER)
        kwargs.setdefault("text_color", "#ffffff")
        kwargs.setdefault("corner_radius", KOSE_YARICAP_KUCUK)
        kwargs.setdefault("font", (Font.AILE, 13, "bold"))
        kwargs.setdefault("height", 36)
        super().__init__(master, **kwargs)


class IkincilButon(ctk.CTkButton):
    """İkincil/şeffaf buton."""

    def __init__(self, master, **kwargs):
        kwargs.setdefault("fg_color", Renk.YUZEY_2)
        kwargs.setdefault("hover_color", Renk.YUZEY_HOVER)
        kwargs.setdefault("text_color", Renk.METIN)
        kwargs.setdefault("corner_radius", KOSE_YARICAP_KUCUK)
        kwargs.setdefault("font", (Font.AILE, 13))
        kwargs.setdefault("height", 36)
        kwargs.setdefault("border_width", 1)
        kwargs.setdefault("border_color", Renk.KENARLIK)
        super().__init__(master, **kwargs)


class TehlikeButon(ctk.CTkButton):
    """Silme/iptal için kırmızı buton."""

    def __init__(self, master, **kwargs):
        kwargs.setdefault("fg_color", Renk.HATA)
        kwargs.setdefault("hover_color", "#c62828")
        kwargs.setdefault("text_color", "#ffffff")
        kwargs.setdefault("corner_radius", KOSE_YARICAP_KUCUK)
        kwargs.setdefault("font", (Font.AILE, 13, "bold"))
        kwargs.setdefault("height", 36)
        super().__init__(master, **kwargs)


# ════════════════════════════════════════════════════════════
class SidebarButon(ctk.CTkButton):
    """Sidebar navigasyon butonu."""

    def __init__(self, master, ikon: str, etiket: str,
                 komut: Callable[[], None], **kwargs):
        super().__init__(
            master,
            text=f"  {ikon}   {etiket}",
            anchor="w",
            command=komut,
            fg_color="transparent",
            hover_color=Renk.SIDEBAR_HOVER,
            text_color=Renk.METIN_SILIK,
            corner_radius=KOSE_YARICAP_KUCUK,
            font=(Font.AILE, 13),
            height=42,
            **kwargs,
        )

    def aktif_yap(self, aktif: bool) -> None:
        if aktif:
            self.configure(
                fg_color=Renk.SIDEBAR_AKTIF,
                text_color="#ffffff",
                font=(Font.AILE, 13, "bold"),
            )
        else:
            self.configure(
                fg_color="transparent",
                text_color=Renk.METIN_SILIK,
                font=(Font.AILE, 13),
            )


# ════════════════════════════════════════════════════════════
class Bolum(ctk.CTkFrame):
    """Başlıklı içerik bloğu."""

    def __init__(self, master, baslik: str, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        ctk.CTkLabel(
            self, text=baslik, font=Font.ALT_BASLIK,
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", pady=(0, 8))
        self.icerik = ctk.CTkFrame(self, fg_color="transparent")
        self.icerik.pack(fill="both", expand=True)


# ════════════════════════════════════════════════════════════
class FormDialog(ctk.CTkToplevel):
    """Modal form penceresi taban sınıfı."""

    def __init__(self, master, baslik: str, genislik: int = 480,
                 yukseklik: int = 520):
        super().__init__(master)
        self.title(baslik)
        self.geometry(f"{genislik}x{yukseklik}")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.resizable(False, False)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass
        self.sonuc: dict | None = None

        # Başlık
        baslik_cerceve = ctk.CTkFrame(
            self, fg_color=Renk.YUZEY, corner_radius=0, height=56,
        )
        baslik_cerceve.pack(fill="x")
        baslik_cerceve.pack_propagate(False)
        ctk.CTkLabel(
            baslik_cerceve, text=baslik, font=Font.BASLIK,
            text_color=Renk.METIN,
        ).pack(side="left", padx=20)

        # İçerik
        self.govde = ctk.CTkScrollableFrame(
            self, fg_color=Renk.ARKAPLAN, corner_radius=0,
        )
        self.govde.pack(fill="both", expand=True, padx=12, pady=12)

        # Düğme alanı
        self.dugme_alani = ctk.CTkFrame(self, fg_color=Renk.YUZEY,
                                         corner_radius=0, height=64)
        self.dugme_alani.pack(fill="x")
        self.dugme_alani.pack_propagate(False)
        IkincilButon(
            self.dugme_alani, text="İptal", width=100,
            command=self._iptal,
        ).pack(side="right", padx=(0, 16), pady=14)
        BirincilButon(
            self.dugme_alani, text="Kaydet", width=120,
            command=self._kaydet,
        ).pack(side="right", padx=(0, 8), pady=14)

    def alan_ekle(self, etiket: str, varsayilan: str = "",
                  ipucu: str = "") -> ctk.CTkEntry:
        ctk.CTkLabel(
            self.govde, text=etiket, font=(Font.AILE, 12, "bold"),
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", padx=4, pady=(8, 4))
        entry = ctk.CTkEntry(
            self.govde, font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, border_color=Renk.KENARLIK,
            text_color=Renk.METIN, placeholder_text=ipucu,
        )
        if varsayilan:
            entry.insert(0, varsayilan)
        entry.pack(fill="x", padx=4)
        return entry

    def secim_ekle(self, etiket: str, secenekler: list[str],
                   varsayilan: str | None = None) -> ctk.CTkOptionMenu:
        ctk.CTkLabel(
            self.govde, text=etiket, font=(Font.AILE, 12, "bold"),
            text_color=Renk.METIN, anchor="w",
        ).pack(fill="x", padx=4, pady=(8, 4))
        var = ctk.StringVar(value=varsayilan or secenekler[0])
        menu = ctk.CTkOptionMenu(
            self.govde, values=secenekler, variable=var,
            font=Font.NORMAL, height=36,
            fg_color=Renk.YUZEY, button_color=Renk.YUZEY_2,
            button_hover_color=Renk.YUZEY_HOVER,
            dropdown_fg_color=Renk.YUZEY,
            text_color=Renk.METIN,
        )
        menu.pack(fill="x", padx=4)
        return menu

    def _kaydet(self) -> None:
        try:
            self.sonuc = self.dogrula_ve_topla()
            self.destroy()
        except (ValueError, KeyError) as e:
            self._hata_goster(str(e))

    def _iptal(self) -> None:
        self.sonuc = None
        self.destroy()

    def _hata_goster(self, mesaj: str) -> None:
        BilgiKutusu(self, "Hata", mesaj, tip="hata").bekle()

    # Alt sınıflar tarafından override edilir
    def dogrula_ve_topla(self) -> dict:
        raise NotImplementedError


# ════════════════════════════════════════════════════════════
class BilgiKutusu(ctk.CTkToplevel):
    """Basit bilgi/uyarı/hata penceresi."""

    RENKLER = {
        "bilgi": Renk.BIRINCIL,
        "basari": Renk.BASARI,
        "uyari": Renk.UYARI,
        "hata": Renk.HATA,
    }
    IKONLAR = {
        "bilgi": "ℹ️", "basari": "✅", "uyari": "⚠️", "hata": "❌",
    }

    def __init__(self, master, baslik: str, mesaj: str,
                 tip: str = "bilgi"):
        super().__init__(master)
        self.title(baslik)
        self.geometry("400x180")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.resizable(False, False)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass

        renk = self.RENKLER.get(tip, Renk.BIRINCIL)
        ikon = self.IKONLAR.get(tip, "ℹ️")

        ctk.CTkLabel(
            self, text=ikon, font=(Font.AILE, 38),
            text_color=renk,
        ).pack(pady=(20, 4))
        ctk.CTkLabel(
            self, text=mesaj, font=Font.NORMAL,
            text_color=Renk.METIN, wraplength=360,
        ).pack(padx=20)
        BirincilButon(
            self, text="Tamam", width=120, command=self.destroy,
        ).pack(pady=20)

    def bekle(self) -> None:
        self.wait_window()


# ════════════════════════════════════════════════════════════
class OnayKutusu(ctk.CTkToplevel):
    """Evet/Hayır onay penceresi."""

    def __init__(self, master, baslik: str, mesaj: str):
        super().__init__(master)
        self.title(baslik)
        self.geometry("420x190")
        self.configure(fg_color=Renk.ARKAPLAN)
        self.resizable(False, False)
        self.transient(master)
        try:
            self.grab_set()
        except Exception:
            pass

        self.sonuc = False

        ctk.CTkLabel(
            self, text="❓", font=(Font.AILE, 38),
            text_color=Renk.UYARI,
        ).pack(pady=(20, 4))
        ctk.CTkLabel(
            self, text=mesaj, font=Font.NORMAL,
            text_color=Renk.METIN, wraplength=380,
        ).pack(padx=20)

        dugmeler = ctk.CTkFrame(self, fg_color="transparent")
        dugmeler.pack(pady=18)
        IkincilButon(
            dugmeler, text="Hayır", width=110, command=self._hayir,
        ).pack(side="left", padx=8)
        TehlikeButon(
            dugmeler, text="Evet", width=110, command=self._evet,
        ).pack(side="left", padx=8)

    def _evet(self) -> None:
        self.sonuc = True
        self.destroy()

    def _hayir(self) -> None:
        self.sonuc = False
        self.destroy()

    def cevap_al(self) -> bool:
        self.wait_window()
        return self.sonuc


# ════════════════════════════════════════════════════════════
class IlerlemeCubugu(ctk.CTkFrame):
    """Etiketli ilerleme çubuğu."""

    def __init__(self, master, etiket: str, oran: float = 0.0,
                 renk: str = Renk.BIRINCIL, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        ust = ctk.CTkFrame(self, fg_color="transparent")
        ust.pack(fill="x")
        self.etiket = ctk.CTkLabel(
            ust, text=etiket, font=Font.KUCUK,
            text_color=Renk.METIN_SILIK, anchor="w",
        )
        self.etiket.pack(side="left")
        self.yuzde = ctk.CTkLabel(
            ust, text=f"%{oran*100:.0f}", font=Font.KUCUK,
            text_color=Renk.METIN, anchor="e",
        )
        self.yuzde.pack(side="right")
        self.bar = ctk.CTkProgressBar(
            self, progress_color=renk,
            fg_color=Renk.YUZEY_2, height=8, corner_radius=4,
        )
        self.bar.pack(fill="x", pady=(4, 0))
        self.bar.set(max(0.0, min(1.0, oran)))

    def guncelle(self, oran: float) -> None:
        oran = max(0.0, min(1.0, oran))
        self.bar.set(oran)
        self.yuzde.configure(text=f"%{oran*100:.0f}")
