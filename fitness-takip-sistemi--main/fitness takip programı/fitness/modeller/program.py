"""Program modeli — haftalık antrenman planı."""

from __future__ import annotations
from typing import Any


class Program:
    """Haftalık antrenman programı (gün → egzersiz adları)."""

    GUNLER = (
        "pazartesi", "sali", "carsamba", "persembe",
        "cuma", "cumartesi", "pazar",
    )

    def __init__(self, ad: str, aciklama: str = "") -> None:
        self.ad = ad
        self.aciklama = aciklama
        self.gunler: dict[str, list[str]] = {g: [] for g in self.GUNLER}

    def gune_ekle(self, gun: str, egzersiz_adi: str) -> None:
        gun = gun.lower()
        if gun not in self.GUNLER:
            raise ValueError(f"Geçersiz gün: {gun}")
        self.gunler[gun].append(egzersiz_adi)

    def gunden_cikar(self, gun: str, egzersiz_adi: str) -> bool:
        gun = gun.lower()
        if gun in self.gunler and egzersiz_adi in self.gunler[gun]:
            self.gunler[gun].remove(egzersiz_adi)
            return True
        return False

    def haftalik_ozet(self) -> str:
        satirlar = [f"📋 {self.ad}"]
        if self.aciklama:
            satirlar.append(f"   {self.aciklama}")
        for gun in self.GUNLER:
            ezler = self.gunler.get(gun, [])
            if ezler:
                satirlar.append(f"  • {gun.capitalize():10s}: {', '.join(ezler)}")
            else:
                satirlar.append(f"  • {gun.capitalize():10s}: dinlenme")
        return "\n".join(satirlar)

    def to_dict(self) -> dict[str, Any]:
        return {
            "ad": self.ad,
            "aciklama": self.aciklama,
            "gunler": self.gunler,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Program":
        p = cls(ad=d["ad"], aciklama=d.get("aciklama", ""))
        for gun, ezler in d.get("gunler", {}).items():
            p.gunler[gun] = list(ezler)
        return p
