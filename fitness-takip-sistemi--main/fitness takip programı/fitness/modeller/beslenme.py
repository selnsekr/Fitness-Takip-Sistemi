"""Beslenme modeli — günlük öğünlerin toplandığı kayıt."""

from __future__ import annotations
from datetime import datetime
from typing import Any

from .ogun import Ogun


class Beslenme:
    """Belirli bir tarihteki tüm öğünler ve su tüketimi."""

    def __init__(self, tarih: str | None = None) -> None:
        self.tarih = tarih or datetime.now().date().isoformat()
        self.ogunler: list[Ogun] = []
        self.su_litre: float = 0.0

    def ogun_ekle(self, ogun: Ogun) -> None:
        self.ogunler.append(ogun)

    def su_ekle(self, litre: float) -> None:
        self.su_litre = round(self.su_litre + float(litre), 2)

    def ogun_sil(self, ogun_ismi: str) -> bool:
        """Belirtilen isimdeki öğünü (örn: 'kahvalti') listeden tamamen siler."""
        ilk_uzunluk = len(self.ogunler)
        self.ogunler = [o for o in self.ogunler if o.ad != ogun_ismi]
        return len(self.ogunler) < ilk_uzunluk

    @property
    def toplam_kalori(self) -> float:
        return round(sum(o.toplam_kalori for o in self.ogunler), 1)

    @property
    def toplam_protein(self) -> float:
        return round(sum(o.toplam_protein for o in self.ogunler), 1)

    @property
    def toplam_karbonhidrat(self) -> float:
        return round(sum(o.toplam_karbonhidrat for o in self.ogunler), 1)

    @property
    def toplam_yag(self) -> float:
        return round(sum(o.toplam_yag for o in self.ogunler), 1)

    def makro_dagilimi(self) -> dict[str, float]:
        """Makroların yüzdesel dağılımı (kalori bazında)."""
        kal = self.toplam_kalori
        if kal == 0:
            return {"protein": 0, "karbonhidrat": 0, "yag": 0}
        return {
            "protein": round((self.toplam_protein * 4 / kal) * 100, 1),
            "karbonhidrat": round((self.toplam_karbonhidrat * 4 / kal) * 100, 1),
            "yag": round((self.toplam_yag * 9 / kal) * 100, 1),
        }

    def to_dict(self) -> dict[str, Any]:
        return {
            "tarih": self.tarih,
            "ogunler": [o.to_dict() for o in self.ogunler],
            "su_litre": self.su_litre,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Beslenme":
        b = cls(tarih=d.get("tarih"))
        b.ogunler = [Ogun.from_dict(o) for o in d.get("ogunler", [])]
        b.su_litre = float(d.get("su_litre", 0.0))
        return b

    def ozet(self) -> str:
        return (
            f"{self.tarih} — {self.toplam_kalori:.0f} kcal | "
            f"P:{self.toplam_protein:.0f} K:{self.toplam_karbonhidrat:.0f} "
            f"Y:{self.toplam_yag:.0f} | Su: {self.su_litre:.1f} L"
        )