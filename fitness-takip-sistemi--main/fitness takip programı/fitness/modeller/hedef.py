"""Hedef modeli — kilo verme / kas kazanma / formda kalma."""

from __future__ import annotations
from datetime import datetime
from typing import Any


class Hedef:
    """Sporcunun belirlediği fitness hedefi."""

    TIPLER = ("kilo_verme", "kas_kazanma", "formda_kalma")

    def __init__(
        self,
        tip: str,
        baslangic_kilo: float,
        hedef_kilo: float,
        sure_hafta: int,
        olusturma_tarihi: str | None = None,
    ) -> None:
        if tip not in self.TIPLER:
            raise ValueError(f"Geçersiz hedef tipi: {tip}")
        self.tip = tip
        self.baslangic_kilo = float(baslangic_kilo)
        self.hedef_kilo = float(hedef_kilo)
        self.sure_hafta = int(sure_hafta)
        self.olusturma_tarihi = olusturma_tarihi or datetime.now().date().isoformat()

    @property
    def haftalik_degisim(self) -> float:
        """Hedefe ulaşmak için haftalık kilo değişimi (kg)."""
        if self.sure_hafta == 0:
            return 0.0
        return round((self.hedef_kilo - self.baslangic_kilo) / self.sure_hafta, 2)

    def ilerleme_yuzdesi(self, mevcut_kilo: float) -> float:
        toplam_fark = self.hedef_kilo - self.baslangic_kilo
        if abs(toplam_fark) < 0.01:
            return 100.0
        gerceklesen = mevcut_kilo - self.baslangic_kilo
        oran = gerceklesen / toplam_fark
        return round(max(0.0, min(100.0, oran * 100)), 1)

    def kalori_ayarlamasi(self, bakim_kalorisi: float) -> float:
        """Hedef tipine göre günlük kalori önerisi."""
        if self.tip == "kilo_verme":
            return round(bakim_kalorisi - 500, 0)
        if self.tip == "kas_kazanma":
            return round(bakim_kalorisi + 300, 0)
        return round(bakim_kalorisi, 0)

    def to_dict(self) -> dict[str, Any]:
        return {
            "tip": self.tip,
            "baslangic_kilo": self.baslangic_kilo,
            "hedef_kilo": self.hedef_kilo,
            "sure_hafta": self.sure_hafta,
            "olusturma_tarihi": self.olusturma_tarihi,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Hedef":
        return cls(
            tip=d["tip"],
            baslangic_kilo=d["baslangic_kilo"],
            hedef_kilo=d["hedef_kilo"],
            sure_hafta=d["sure_hafta"],
            olusturma_tarihi=d.get("olusturma_tarihi"),
        )

    def __str__(self) -> str:
        return (
            f"{self.tip.replace('_', ' ').title()}: "
            f"{self.baslangic_kilo}kg → {self.hedef_kilo}kg "
            f"({self.sure_hafta} hafta, {self.haftalik_degisim:+.2f}kg/hafta)"
        )
