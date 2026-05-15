"""Takip modeli — kilo ve vücut ölçü kayıtları."""

from __future__ import annotations
from datetime import datetime, date, timedelta
from typing import Any


class OlcuKaydi:
    """Tek bir tartım/ölçüm anı."""

    def __init__(
        self,
        tarih: str,
        kilo: float,
        bel: float | None = None,
        gogus: float | None = None,
        kalca: float | None = None,
        kol: float | None = None,
        bacak: float | None = None,
    ) -> None:
        self.tarih = tarih
        self.kilo = float(kilo)
        self.bel = bel
        self.gogus = gogus
        self.kalca = kalca
        self.kol = kol
        self.bacak = bacak

    def to_dict(self) -> dict[str, Any]:
        return {
            "tarih": self.tarih,
            "kilo": self.kilo,
            "bel": self.bel,
            "gogus": self.gogus,
            "kalca": self.kalca,
            "kol": self.kol,
            "bacak": self.bacak,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OlcuKaydi":
        return cls(
            tarih=d["tarih"],
            kilo=d["kilo"],
            bel=d.get("bel"),
            gogus=d.get("gogus"),
            kalca=d.get("kalca"),
            kol=d.get("kol"),
            bacak=d.get("bacak"),
        )


class Takip:
    """Sporcunun zaman içindeki ölçü/kilo değişiklikleri."""

    def __init__(self) -> None:
        self.kayitlar: list[OlcuKaydi] = []

    def kayit_ekle(self, kayit: OlcuKaydi) -> None:
        self.kayitlar.append(kayit)
        self.kayitlar.sort(key=lambda k: k.tarih)

    def son_kilo(self) -> float | None:
        return self.kayitlar[-1].kilo if self.kayitlar else None

    def kilo_degisimi(self, gun_sayisi: int = 7) -> float | None:
        """Son N gün içerisindeki kilo değişimi."""
        if len(self.kayitlar) < 2:
            return None
        bugun = date.today()
        esik = bugun - timedelta(days=gun_sayisi)
        eski = next(
            (k for k in self.kayitlar if date.fromisoformat(k.tarih) >= esik),
            self.kayitlar[0],
        )
        son = self.kayitlar[-1]
        return round(son.kilo - eski.kilo, 2)

    def to_dict(self) -> dict[str, Any]:
        return {"kayitlar": [k.to_dict() for k in self.kayitlar]}

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Takip":
        t = cls()
        t.kayitlar = [OlcuKaydi.from_dict(k) for k in d.get("kayitlar", [])]
        return t
