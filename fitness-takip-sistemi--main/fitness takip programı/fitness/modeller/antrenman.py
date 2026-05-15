"""Antrenman ve Set modelleri."""

from __future__ import annotations
from datetime import datetime
from typing import Any

from .egzersiz import Egzersiz


class Set:
    """Bir egzersizin tek bir seti — tekrar sayısı ve ağırlık."""

    def __init__(self, tekrar: int, agirlik: float = 0.0, dinlenme_sn: int = 60) -> None:
        self.tekrar = int(tekrar)
        self.agirlik = float(agirlik)
        self.dinlenme_sn = int(dinlenme_sn)

    @property
    def hacim(self) -> float:
        return self.tekrar * self.agirlik

    def to_dict(self) -> dict[str, Any]:
        return {
            "tekrar": self.tekrar,
            "agirlik": self.agirlik,
            "dinlenme_sn": self.dinlenme_sn,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Set":
        return cls(
            tekrar=d["tekrar"],
            agirlik=d.get("agirlik", 0.0),
            dinlenme_sn=d.get("dinlenme_sn", 60),
        )

    def __str__(self) -> str:
        if self.agirlik > 0:
            return f"{self.tekrar} tekrar × {self.agirlik} kg"
        return f"{self.tekrar} tekrar (vücut ağırlığı)"


class _EgzersizKaydi:
    """Bir antrenman içerisindeki egzersiz + setler bloğu."""

    def __init__(self, egzersiz: Egzersiz, setler: list[Set] | None = None,
                 sure_dakika: int = 0) -> None:
        self.egzersiz = egzersiz
        self.setler: list[Set] = setler or []
        self.sure_dakika = int(sure_dakika)

    @property
    def toplam_hacim(self) -> float:
        return sum(s.hacim for s in self.setler)

    @property
    def toplam_tekrar(self) -> int:
        return sum(s.tekrar for s in self.setler)

    def to_dict(self) -> dict[str, Any]:
        return {
            "egzersiz": self.egzersiz.to_dict(),
            "setler": [s.to_dict() for s in self.setler],
            "sure_dakika": self.sure_dakika,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "_EgzersizKaydi":
        return cls(
            egzersiz=Egzersiz.from_dict(d["egzersiz"]),
            setler=[Set.from_dict(s) for s in d.get("setler", [])],
            sure_dakika=d.get("sure_dakika", 0),
        )


class Antrenman:
    """Belirli bir tarihte yapılan antrenman seansı."""

    def __init__(self, tarih: str | None = None, notlar: str = "") -> None:
        self.tarih = tarih or datetime.now().date().isoformat()
        self.kayitlar: list[_EgzersizKaydi] = []
        self.notlar = notlar

    def egzersiz_ekle(
        self,
        egzersiz: Egzersiz,
        setler: list[Set],
        sure_dakika: int = 0,
    ) -> None:
        self.kayitlar.append(_EgzersizKaydi(egzersiz, setler, sure_dakika))

    @property
    def toplam_sure_dakika(self) -> int:
        return sum(k.sure_dakika for k in self.kayitlar)

    @property
    def toplam_hacim(self) -> float:
        return round(sum(k.toplam_hacim for k in self.kayitlar), 1)

    @property
    def toplam_set(self) -> int:
        return sum(len(k.setler) for k in self.kayitlar)

    def yakilan_kalori(self, sporcu_kilo_kg: float) -> float:
        toplam = 0.0
        for kayit in self.kayitlar:
            sure = kayit.sure_dakika or 10  # set başına ~10 dk varsayım
            toplam += kayit.egzersiz.kalori_yakimi(sporcu_kilo_kg, sure)
        return round(toplam, 1)

    def to_dict(self) -> dict[str, Any]:
        return {
            "tarih": self.tarih,
            "notlar": self.notlar,
            "kayitlar": [k.to_dict() for k in self.kayitlar],
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Antrenman":
        ant = cls(tarih=d.get("tarih"), notlar=d.get("notlar", ""))
        ant.kayitlar = [_EgzersizKaydi.from_dict(k) for k in d.get("kayitlar", [])]
        return ant

    def ozet(self) -> str:
        return (
            f"{self.tarih} — {len(self.kayitlar)} egzersiz, "
            f"{self.toplam_set} set, hacim: {self.toplam_hacim} kg"
        )
