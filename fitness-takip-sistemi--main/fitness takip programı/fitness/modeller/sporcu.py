"""Sporcu modeli — sistemin merkezi sınıfı."""

from __future__ import annotations
from datetime import datetime, date
from typing import Any

from .antrenman import Antrenman
from .beslenme import Beslenme
from .hedef import Hedef
from .program import Program
from .hatirlatma import Hatirlatma
from .takip import Takip, OlcuKaydi


class Sporcu:
    """Bir kullanıcıyı temsil eder; tüm fitness verilerini taşır."""

    AKTIVITE_CARPANLARI = {
        "sedanter": 1.2,
        "hafif": 1.375,
        "orta": 1.55,
        "yuksek": 1.725,
        "ekstrem": 1.9,
    }
    GECERLI_CINSIYETLER = ("erkek", "kadin")

    def __init__(
        self,
        kullanici_adi: str,
        ad: str,
        yas: int,
        cinsiyet: str,
        boy_cm: float,
        kilo_kg: float,
        aktivite_seviyesi: str = "orta",
    ) -> None:
        self.kullanici_adi = kullanici_adi
        self.ad = ad
        self.yas = int(yas)
        self.cinsiyet = cinsiyet.lower()
        if self.cinsiyet not in self.GECERLI_CINSIYETLER:
            raise ValueError("Cinsiyet 'erkek' veya 'kadin' olmalı")
        self.boy_cm = float(boy_cm)
        self.kilo_kg = float(kilo_kg)
        self.aktivite_seviyesi = aktivite_seviyesi

        self.kayit_tarihi: str = datetime.now().isoformat(timespec="seconds")
        self.antrenmanlar: list[Antrenman] = []
        self.beslenmeler: list[Beslenme] = []
        self.programlar: list[Program] = []
        self.hatirlatmalar: list[Hatirlatma] = []
        self.takip: Takip = Takip()
        self.hedef: Hedef | None = None

        # Gamification
        self.xp: int = 0
        self.seviye: int = 1
        self.rozetler: list[str] = []
        self.streak: int = 0
        self.son_aktivite_tarihi: str | None = None

    # ─── Hesaplamalar ────────────────────────────────────────────
    def bmi(self) -> float:
        boy_m = self.boy_cm / 100.0
        return round(self.kilo_kg / (boy_m ** 2), 2)

    def bmi_kategori(self) -> str:
        b = self.bmi()
        if b < 18.5:
            return "Zayıf"
        if b < 25:
            return "Normal"
        if b < 30:
            return "Fazla Kilolu"
        if b < 35:
            return "Obez (1. Sınıf)"
        return "Obez (2.+ Sınıf)"

    def bmr(self) -> float:
        """Mifflin-St Jeor formülü ile bazal metabolizma hızı."""
        if self.cinsiyet == "erkek":
            deger = 10 * self.kilo_kg + 6.25 * self.boy_cm - 5 * self.yas + 5
        else:
            deger = 10 * self.kilo_kg + 6.25 * self.boy_cm - 5 * self.yas - 161
        return round(deger, 1)

    def gunluk_kalori_ihtiyaci(self) -> float:
        carpan = self.AKTIVITE_CARPANLARI.get(self.aktivite_seviyesi, 1.55)
        return round(self.bmr() * carpan, 0)

    def hedef_kalori(self) -> float:
        bakim = self.gunluk_kalori_ihtiyaci()
        if self.hedef is None:
            return bakim
        return self.hedef.kalori_ayarlamasi(bakim)

    # ─── Veri ekleme yöntemleri ─────────────────────────────────
    def antrenman_ekle(self, antrenman: Antrenman) -> None:
        self.antrenmanlar.append(antrenman)
        self._aktivite_kaydet(antrenman.tarih)

    def beslenme_ekle(self, beslenme: Beslenme) -> None:
        # Aynı tarih varsa üzerine yaz
        for i, b in enumerate(self.beslenmeler):
            if b.tarih == beslenme.tarih:
                self.beslenmeler[i] = beslenme
                return
        self.beslenmeler.append(beslenme)

    def program_ekle(self, program: Program) -> None:
        self.programlar.append(program)

    def hatirlatma_ekle(self, hatirlatma: Hatirlatma) -> None:
        self.hatirlatmalar.append(hatirlatma)

    def kilo_kaydet(self, kilo: float, tarih: str | None = None, **olculer: float) -> None:
        tarih = tarih or date.today().isoformat()
        kayit = OlcuKaydi(tarih=tarih, kilo=kilo, **olculer)
        self.takip.kayit_ekle(kayit)
        self.kilo_kg = float(kilo)

    def _aktivite_kaydet(self, tarih: str) -> None:
        """Streak güncellemesi (gamification servisi tarafından da çağrılır)."""
        if self.son_aktivite_tarihi is None:
            self.streak = 1
        else:
            try:
                onceki = date.fromisoformat(self.son_aktivite_tarihi)
                yeni = date.fromisoformat(tarih)
                fark = (yeni - onceki).days
                if fark == 1:
                    self.streak += 1
                elif fark > 1:
                    self.streak = 1
                # fark == 0: aynı gün ek antrenman, streak değişmez
            except ValueError:
                self.streak = 1
        self.son_aktivite_tarihi = tarih

    # ─── Serileştirme ───────────────────────────────────────────
    def to_dict(self) -> dict[str, Any]:
        return {
            "kullanici_adi": self.kullanici_adi,
            "ad": self.ad,
            "yas": self.yas,
            "cinsiyet": self.cinsiyet,
            "boy_cm": self.boy_cm,
            "kilo_kg": self.kilo_kg,
            "aktivite_seviyesi": self.aktivite_seviyesi,
            "kayit_tarihi": self.kayit_tarihi,
            "antrenmanlar": [a.to_dict() for a in self.antrenmanlar],
            "beslenmeler": [b.to_dict() for b in self.beslenmeler],
            "programlar": [p.to_dict() for p in self.programlar],
            "hatirlatmalar": [h.to_dict() for h in self.hatirlatmalar],
            "takip": self.takip.to_dict(),
            "hedef": self.hedef.to_dict() if self.hedef else None,
            "xp": self.xp,
            "seviye": self.seviye,
            "rozetler": self.rozetler,
            "streak": self.streak,
            "son_aktivite_tarihi": self.son_aktivite_tarihi,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Sporcu":
        s = cls(
            kullanici_adi=d["kullanici_adi"],
            ad=d["ad"],
            yas=d["yas"],
            cinsiyet=d["cinsiyet"],
            boy_cm=d["boy_cm"],
            kilo_kg=d["kilo_kg"],
            aktivite_seviyesi=d.get("aktivite_seviyesi", "orta"),
        )
        s.kayit_tarihi = d.get("kayit_tarihi", s.kayit_tarihi)
        s.antrenmanlar = [Antrenman.from_dict(a) for a in d.get("antrenmanlar", [])]
        s.beslenmeler = [Beslenme.from_dict(b) for b in d.get("beslenmeler", [])]
        s.programlar = [Program.from_dict(p) for p in d.get("programlar", [])]
        s.hatirlatmalar = [Hatirlatma.from_dict(h) for h in d.get("hatirlatmalar", [])]
        s.takip = Takip.from_dict(d.get("takip", {}))
        s.hedef = Hedef.from_dict(d["hedef"]) if d.get("hedef") else None
        s.xp = int(d.get("xp", 0))
        s.seviye = int(d.get("seviye", 1))
        s.rozetler = list(d.get("rozetler", []))
        s.streak = int(d.get("streak", 0))
        s.son_aktivite_tarihi = d.get("son_aktivite_tarihi")
        return s

    def profil_ozeti(self) -> str:
        return (
            f"👤 {self.ad} ({self.kullanici_adi}) — {self.yas} yaş, "
            f"{self.cinsiyet}, {self.boy_cm:.0f}cm / {self.kilo_kg:.1f}kg\n"
            f"   BMI: {self.bmi()} ({self.bmi_kategori()}) | "
            f"BMR: {self.bmr():.0f} kcal | "
            f"Günlük: {self.gunluk_kalori_ihtiyaci():.0f} kcal\n"
            f"   ⭐ Seviye {self.seviye} | XP: {self.xp} | "
            f"🔥 Streak: {self.streak} gün | 🏆 {len(self.rozetler)} rozet"
        )
