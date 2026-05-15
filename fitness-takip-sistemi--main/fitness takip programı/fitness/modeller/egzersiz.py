"""Egzersiz modeli."""

from __future__ import annotations
from typing import Any


class Egzersiz:
    """Tek bir egzersiz tanımı (örn. Bench Press, Squat, Koşu)."""

    KATEGORILER = ("kuvvet", "kardiyo", "esneklik", "fonksiyonel")
    KAS_GRUPLARI = (
        "gogus", "sirt", "bacak", "kol", "omuz",
        "karin", "kalca", "tum_vucut",
    )

    def __init__(
        self,
        ad: str,
        kategori: str,
        hedef_kas: str,
        aciklama: str = "",
        met: float = 6.0,
    ) -> None:
        self.ad = ad
        self.kategori = kategori
        self.hedef_kas = hedef_kas
        self.aciklama = aciklama
        self.met = float(met)

    def kalori_yakimi(self, kilo_kg: float, dakika: int) -> float:
        """MET formülü: kalori = MET * kilo * (dakika/60)."""
        return round(self.met * kilo_kg * (dakika / 60.0), 1)

    def to_dict(self) -> dict[str, Any]:
        return {
            "ad": self.ad,
            "kategori": self.kategori,
            "hedef_kas": self.hedef_kas,
            "aciklama": self.aciklama,
            "met": self.met,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Egzersiz":
        return cls(
            ad=d["ad"],
            kategori=d["kategori"],
            hedef_kas=d["hedef_kas"],
            aciklama=d.get("aciklama", ""),
            met=d.get("met", 6.0),
        )

    def __str__(self) -> str:
        return f"{self.ad} [{self.kategori} / {self.hedef_kas}]"

    def __repr__(self) -> str:
        return f"Egzersiz({self.ad!r})"
