"""Rozet ve seviye sistemi (gamification)."""

from __future__ import annotations
from ..modeller import Sporcu


class GamificationServisi:
    """XP kazanma, seviye atlama ve rozet kazanma mantığı."""

    XP_TABLOSU = {
        "antrenman": 50,
        "beslenme_kaydi": 20,
        "kilo_kaydi": 15,
        "hedef_belirleme": 30,
        "streak_5": 100,
        "streak_15": 250,
        "streak_30": 500,
    }

    # seviye = 1 + xp // ESIK
    XP_SEVIYE_ESIK = 200

    ROZETLER: dict[str, dict[str, str]] = {
        "ilk_antrenman": {"ad": "🥇 İlk Adım",
                          "aciklama": "İlk antrenmanını tamamladın!"},
        "5_antrenman":   {"ad": "💪 Acemi Sporcu",
                          "aciklama": "5 antrenman tamamladın."},
        "20_antrenman":  {"ad": "🏋️ Tutkulu",
                          "aciklama": "20 antrenman tamamladın."},
        "50_antrenman":  {"ad": "🔥 Dedikasyon",
                          "aciklama": "50 antrenman tamamladın."},
        "streak_7":      {"ad": "🔥 7 Gün Streak",
                          "aciklama": "7 gün üst üste aktif!"},
        "streak_30":     {"ad": "🚀 Süper Streak",
                          "aciklama": "30 gün üst üste aktif!"},
        "ilk_hedef":     {"ad": "🎯 Hedef Belirleyici",
                          "aciklama": "İlk hedefini belirledin."},
        "hedef_basarili":{"ad": "🏆 Hedefe Ulaşan",
                          "aciklama": "Belirlediğin hedefe ulaştın!"},
        "beslenme_7":    {"ad": "🥗 Beslenme Düzeni",
                          "aciklama": "7 gün beslenme kaydı tuttun."},
        "seviye_5":      {"ad": "⭐ Seviye 5",
                          "aciklama": "5. seviyeye ulaştın."},
        "seviye_10":     {"ad": "🌟 Seviye 10",
                          "aciklama": "10. seviyeye ulaştın."},
    }

    def xp_ver(self, sporcu: Sporcu, eylem: str) -> int:
        miktar = self.XP_TABLOSU.get(eylem, 0)
        if miktar == 0:
            return 0
        sporcu.xp += miktar
        self._seviye_guncelle(sporcu)
        return miktar

    def _seviye_guncelle(self, sporcu: Sporcu) -> None:
        yeni_seviye = 1 + sporcu.xp // self.XP_SEVIYE_ESIK
        if yeni_seviye > sporcu.seviye:
            sporcu.seviye = yeni_seviye
            self._rozet_kontrol_seviye(sporcu)

    def _rozet_ver(self, sporcu: Sporcu, anahtar: str) -> bool:
        if anahtar in sporcu.rozetler:
            return False
        if anahtar not in self.ROZETLER:
            return False
        sporcu.rozetler.append(anahtar)
        return True

    def _rozet_kontrol_seviye(self, sporcu: Sporcu) -> list[str]:
        kazanilan = []
        if sporcu.seviye >= 5 and self._rozet_ver(sporcu, "seviye_5"):
            kazanilan.append("seviye_5")
        if sporcu.seviye >= 10 and self._rozet_ver(sporcu, "seviye_10"):
            kazanilan.append("seviye_10")
        return kazanilan

    def antrenman_sonrasi_kontrol(self, sporcu: Sporcu) -> list[str]:
        """Antrenman eklendikten sonra çağırılır; kazanılan rozet anahtarlarını döner."""
        kazanilan = []
        sayi = len(sporcu.antrenmanlar)

        if sayi >= 1 and self._rozet_ver(sporcu, "ilk_antrenman"):
            kazanilan.append("ilk_antrenman")
        if sayi >= 5 and self._rozet_ver(sporcu, "5_antrenman"):
            kazanilan.append("5_antrenman")
        if sayi >= 20 and self._rozet_ver(sporcu, "20_antrenman"):
            kazanilan.append("20_antrenman")
        if sayi >= 50 and self._rozet_ver(sporcu, "50_antrenman"):
            kazanilan.append("50_antrenman")

        # Streak rozetleri
        if sporcu.streak >= 7 and self._rozet_ver(sporcu, "streak_7"):
            self.xp_ver(sporcu, "streak_5")
            kazanilan.append("streak_7")
        if sporcu.streak >= 30 and self._rozet_ver(sporcu, "streak_30"):
            self.xp_ver(sporcu, "streak_30")
            kazanilan.append("streak_30")

        kazanilan.extend(self._rozet_kontrol_seviye(sporcu))
        return kazanilan

    def hedef_sonrasi_kontrol(self, sporcu: Sporcu) -> list[str]:
        kazanilan = []
        if sporcu.hedef and self._rozet_ver(sporcu, "ilk_hedef"):
            kazanilan.append("ilk_hedef")
        return kazanilan

    def beslenme_sonrasi_kontrol(self, sporcu: Sporcu) -> list[str]:
        kazanilan = []
        if len(sporcu.beslenmeler) >= 7 and self._rozet_ver(sporcu, "beslenme_7"):
            kazanilan.append("beslenme_7")
        return kazanilan

    def hedef_basari_kontrol(self, sporcu: Sporcu) -> list[str]:
        if not sporcu.hedef:
            return []
        oran = sporcu.hedef.ilerleme_yuzdesi(sporcu.kilo_kg)
        if oran >= 100 and self._rozet_ver(sporcu, "hedef_basarili"):
            self.xp_ver(sporcu, "hedef_belirleme")
            return ["hedef_basarili"]
        return []

    def rozet_aciklamasi(self, anahtar: str) -> str:
        bilgi = self.ROZETLER.get(anahtar)
        if not bilgi:
            return anahtar
        return f"{bilgi['ad']} — {bilgi['aciklama']}"
