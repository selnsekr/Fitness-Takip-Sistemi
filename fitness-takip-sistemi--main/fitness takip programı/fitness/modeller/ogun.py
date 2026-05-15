"""Öğün ve Yiyecek modelleri."""

from __future__ import annotations
from typing import Any


class Yiyecek:
    """Bir öğüne dahil edilen yiyecek (makro değerleriyle)."""

    def __init__(
        self,
        ad: str,
        miktar_g: float,
        protein: float,
        karbonhidrat: float,
        yag: float,
        kalori: float,
    ) -> None:
        self.ad = ad
        self.miktar_g = float(miktar_g)
        self.protein = float(protein)
        self.karbonhidrat = float(karbonhidrat)
        self.yag = float(yag)
        self.kalori = float(kalori)

    def to_dict(self) -> dict[str, Any]:
        return {
            "ad": self.ad,
            "miktar_g": self.miktar_g,
            "protein": self.protein,
            "karbonhidrat": self.karbonhidrat,
            "yag": self.yag,
            "kalori": self.kalori,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Yiyecek":
        return cls(
            ad=d["ad"],
            miktar_g=d["miktar_g"],
            protein=d["protein"],
            karbonhidrat=d["karbonhidrat"],
            yag=d["yag"],
            kalori=d["kalori"],
        )

    def __str__(self) -> str:
        return (
            f"{self.ad} ({self.miktar_g:.0f}g) — "
            f"P:{self.protein:.1f} K:{self.karbonhidrat:.1f} "
            f"Y:{self.yag:.1f} | {self.kalori:.0f} kcal"
        )


class Ogun:
    """Tek bir öğün (kahvaltı, öğle, akşam, ara)."""

    GECERLI_OGUNLER = ("kahvalti", "ogle", "aksam", "ara")

    def __init__(self, ad: str, yiyecekler: list[Yiyecek] | None = None) -> None:
        self.ad = ad.lower()
        self.yiyecekler: list[Yiyecek] = yiyecekler or []

    def yiyecek_ekle(self, yiyecek: Yiyecek) -> None:
        self.yiyecekler.append(yiyecek)

    @property
    def toplam_protein(self) -> float:
        return round(sum(y.protein for y in self.yiyecekler), 1)

    @property
    def toplam_karbonhidrat(self) -> float:
        return round(sum(y.karbonhidrat for y in self.yiyecekler), 1)

    @property
    def toplam_yag(self) -> float:
        return round(sum(y.yag for y in self.yiyecekler), 1)

    @property
    def toplam_kalori(self) -> float:
        return round(sum(y.kalori for y in self.yiyecekler), 1)

    def to_dict(self) -> dict[str, Any]:
        return {
            "ad": self.ad,
            "yiyecekler": [y.to_dict() for y in self.yiyecekler],
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Ogun":
        return cls(
            ad=d["ad"],
            yiyecekler=[Yiyecek.from_dict(y) for y in d.get("yiyecekler", [])],
        )

    def __str__(self) -> str:
        return (
            f"{self.ad.capitalize()}: {len(self.yiyecekler)} yiyecek, "
            f"{self.toplam_kalori:.0f} kcal"
        )
