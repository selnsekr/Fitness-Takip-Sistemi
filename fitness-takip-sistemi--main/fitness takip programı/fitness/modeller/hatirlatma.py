"""Hatırlatma modeli."""

from __future__ import annotations
from datetime import datetime
from typing import Any


class Hatirlatma:
    """Sporcunun belirli bir saatte tetiklenen hatırlatması."""

    TIPLER = ("antrenman", "su", "olcum", "beslenme", "genel")

    def __init__(
        self,
        mesaj: str,
        saat: str,
        tip: str = "genel",
        aktif: bool = True,
        gunler: list[str] | None = None,
    ) -> None:
        self.mesaj = mesaj
        self.saat = saat  # "HH:MM"
        self.tip = tip if tip in self.TIPLER else "genel"
        self.aktif = bool(aktif)
        self.gunler = gunler or ["hergun"]

    def aktif_mi(self, su_an: datetime | None = None) -> bool:
        """Şu anki saat hatırlatma saatini geçtiyse True döner (aynı dakikada)."""
        if not self.aktif:
            return False
        su_an = su_an or datetime.now()
        try:
            saat, dakika = map(int, self.saat.split(":"))
        except (ValueError, AttributeError):
            return False
        return su_an.hour == saat and su_an.minute == dakika

    def yaklasiyor_mu(self, su_an: datetime | None = None, esik_dk: int = 30) -> bool:
        """Hatırlatma saati önümüzdeki esik_dk dakika içindeyse True."""
        if not self.aktif:
            return False
        su_an = su_an or datetime.now()
        try:
            saat, dakika = map(int, self.saat.split(":"))
        except (ValueError, AttributeError):
            return False
        toplam_su_an = su_an.hour * 60 + su_an.minute
        toplam_hatirlatma = saat * 60 + dakika
        fark = toplam_hatirlatma - toplam_su_an
        return 0 <= fark <= esik_dk

    def to_dict(self) -> dict[str, Any]:
        return {
            "mesaj": self.mesaj,
            "saat": self.saat,
            "tip": self.tip,
            "aktif": self.aktif,
            "gunler": self.gunler,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Hatirlatma":
        return cls(
            mesaj=d["mesaj"],
            saat=d["saat"],
            tip=d.get("tip", "genel"),
            aktif=d.get("aktif", True),
            gunler=d.get("gunler"),
        )

    def __str__(self) -> str:
        durum = "✅" if self.aktif else "⏸"
        return f"{durum} {self.saat} [{self.tip}] {self.mesaj}"
