"""Hazır egzersiz kütüphanesi."""

from __future__ import annotations
from ..modeller import Egzersiz


class EgzersizKutuphanesi:
    """Önceden tanımlı egzersizleri kategori/kas grubu üzerinden sunar."""

    _VARSAYILAN_EGZERSIZLER: list[Egzersiz] = [
        # ── Kuvvet — Üst Vücut ──
        Egzersiz("Bench Press", "kuvvet", "gogus",
                 "Düz bench üzerinde göğüs egzersizi.", met=6.0),
        Egzersiz("Incline Dumbbell Press", "kuvvet", "gogus",
                 "Üst göğse odaklanan dumbbell hareketi.", met=6.0),
        Egzersiz("Push-Up", "kuvvet", "gogus",
                 "Klasik şınav.", met=8.0),
        Egzersiz("Pull-Up", "kuvvet", "sirt",
                 "Vücut ağırlığıyla barfiks.", met=8.0),
        Egzersiz("Lat Pulldown", "kuvvet", "sirt",
                 "Lat makinesinde kürek çekme.", met=5.5),
        Egzersiz("Barbell Row", "kuvvet", "sirt",
                 "Eğilmiş halterle kürek.", met=6.0),
        Egzersiz("Overhead Press", "kuvvet", "omuz",
                 "Ayakta omuz pres.", met=6.0),
        Egzersiz("Lateral Raise", "kuvvet", "omuz",
                 "Yan omuz açılışı.", met=4.5),
        Egzersiz("Bicep Curl", "kuvvet", "kol",
                 "Dumbbell ile kol bükme.", met=4.5),
        Egzersiz("Tricep Dips", "kuvvet", "kol",
                 "Bench dips ile triceps.", met=6.0),

        # ── Kuvvet — Alt Vücut & Core ──
        Egzersiz("Squat", "kuvvet", "bacak",
                 "Halterli arka çömelme.", met=6.5),
        Egzersiz("Deadlift", "kuvvet", "tum_vucut",
                 "Klasik deadlift.", met=7.0),
        Egzersiz("Lunge", "kuvvet", "bacak",
                 "Hamle.", met=6.0),
        Egzersiz("Leg Press", "kuvvet", "bacak",
                 "Makinada bacak presi.", met=5.5),
        Egzersiz("Hip Thrust", "kuvvet", "kalca",
                 "Kalça itme.", met=5.5),
        Egzersiz("Plank", "kuvvet", "karin",
                 "İzometrik core.", met=4.0),
        Egzersiz("Crunch", "kuvvet", "karin",
                 "Klasik mekik.", met=5.0),

        # ── Kardiyo ──
        Egzersiz("Koşu (orta tempo)", "kardiyo", "tum_vucut",
                 "8 km/h tempoda koşu.", met=8.3),
        Egzersiz("Yürüyüş", "kardiyo", "tum_vucut",
                 "5 km/h yürüyüş.", met=3.5),
        Egzersiz("Bisiklet", "kardiyo", "bacak",
                 "Orta tempo bisiklet.", met=7.5),
        Egzersiz("İp Atlama", "kardiyo", "tum_vucut",
                 "Yüksek yoğunluklu ip.", met=12.0),
        Egzersiz("Yüzme", "kardiyo", "tum_vucut",
                 "Orta tempo serbest.", met=8.0),
        Egzersiz("HIIT", "kardiyo", "tum_vucut",
                 "Yüksek yoğunluklu interval.", met=10.0),

        # ── Esneklik / Fonksiyonel ──
        Egzersiz("Yoga", "esneklik", "tum_vucut",
                 "Genel yoga akışı.", met=3.0),
        Egzersiz("Stretching", "esneklik", "tum_vucut",
                 "Genel esneme.", met=2.5),
        Egzersiz("Burpee", "fonksiyonel", "tum_vucut",
                 "Tam vücut patlayıcı hareket.", met=10.0),
        Egzersiz("Mountain Climber", "fonksiyonel", "tum_vucut",
                 "Plank pozisyonunda diz çekme.", met=8.0),
    ]

    def __init__(self) -> None:
        self._egzersizler: list[Egzersiz] = list(self._VARSAYILAN_EGZERSIZLER)

    def tum_egzersizler(self) -> list[Egzersiz]:
        return list(self._egzersizler)

    def kategoriye_gore(self, kategori: str) -> list[Egzersiz]:
        return [e for e in self._egzersizler if e.kategori == kategori.lower()]

    def kas_grubuna_gore(self, kas_grubu: str) -> list[Egzersiz]:
        return [e for e in self._egzersizler if e.hedef_kas == kas_grubu.lower()]

    def ada_gore_bul(self, ad: str) -> Egzersiz | None:
        ad_lower = ad.lower()
        for e in self._egzersizler:
            if e.ad.lower() == ad_lower:
                return e
        return None

    def egzersiz_ekle(self, egzersiz: Egzersiz) -> None:
        if self.ada_gore_bul(egzersiz.ad):
            raise ValueError(f"'{egzersiz.ad}' egzersizi zaten mevcut")
        self._egzersizler.append(egzersiz)

    def listele(self) -> str:
        if not self._egzersizler:
            return "Kütüphane boş."
        # Kategoriye göre grupla
        gruplar: dict[str, list[Egzersiz]] = {}
        for e in self._egzersizler:
            gruplar.setdefault(e.kategori, []).append(e)
        satirlar = []
        for kategori, ezler in gruplar.items():
            satirlar.append(f"\n  ── {kategori.upper()} ──")
            for i, e in enumerate(ezler, 1):
                satirlar.append(f"   {i:2d}. {e}")
        return "\n".join(satirlar)
