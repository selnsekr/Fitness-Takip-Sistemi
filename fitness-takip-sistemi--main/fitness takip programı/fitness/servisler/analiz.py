"""İlerleme analizi — günlük, haftalık ve performans raporları."""

from __future__ import annotations
from datetime import date, datetime, timedelta

from ..modeller import Sporcu


class AnalizServisi:
    """Sporcunun antrenman/beslenme verisini analiz eder."""

    # ─── Günlük ────────────────────────────────────────────────
    def gunluk_rapor(self, sporcu: Sporcu, tarih: str | None = None) -> str:
        tarih = tarih or date.today().isoformat()
        ant_listesi = [a for a in sporcu.antrenmanlar if a.tarih == tarih]
        besl = next((b for b in sporcu.beslenmeler if b.tarih == tarih), None)

        satirlar = [f"📅 Günlük Rapor — {tarih}"]
        satirlar.append("─" * 40)

        if ant_listesi:
            for a in ant_listesi:
                satirlar.append(f"  🏋️  {a.ozet()}")
                kal = a.yakilan_kalori(sporcu.kilo_kg)
                satirlar.append(f"      Yakılan kalori: ~{kal:.0f} kcal")
        else:
            satirlar.append("  🏋️  Bugün antrenman kaydı yok.")

        if besl:
            satirlar.append(f"  🥗 {besl.ozet()}")
            makro = besl.makro_dagilimi()
            satirlar.append(
                f"      Makro %: P {makro['protein']} | "
                f"K {makro['karbonhidrat']} | Y {makro['yag']}"
            )
            hedef_kal = sporcu.hedef_kalori()
            fark = besl.toplam_kalori - hedef_kal
            isaret = "+" if fark >= 0 else ""
            satirlar.append(
                f"      Hedef: {hedef_kal:.0f} kcal | Fark: {isaret}{fark:.0f}"
            )
        else:
            satirlar.append("  🥗 Bugün beslenme kaydı yok.")

        return "\n".join(satirlar)

    # ─── Haftalık ──────────────────────────────────────────────
    def haftalik_rapor(self, sporcu: Sporcu) -> str:
        bugun = date.today()
        bir_hafta_once = bugun - timedelta(days=6)

        ant_hafta = [
            a for a in sporcu.antrenmanlar
            if self._tarih_aralikta(a.tarih, bir_hafta_once, bugun)
        ]
        besl_hafta = [
            b for b in sporcu.beslenmeler
            if self._tarih_aralikta(b.tarih, bir_hafta_once, bugun)
        ]

        toplam_hacim = sum(a.toplam_hacim for a in ant_hafta)
        toplam_set = sum(a.toplam_set for a in ant_hafta)
        toplam_kalori_yakim = sum(
            a.yakilan_kalori(sporcu.kilo_kg) for a in ant_hafta
        )

        ort_kalori_alim = (
            sum(b.toplam_kalori for b in besl_hafta) / len(besl_hafta)
            if besl_hafta else 0
        )
        ort_protein = (
            sum(b.toplam_protein for b in besl_hafta) / len(besl_hafta)
            if besl_hafta else 0
        )

        kilo_degisim = sporcu.takip.kilo_degisimi(7)

        satirlar = [
            f"📊 Haftalık Rapor — {bir_hafta_once} → {bugun}",
            "─" * 50,
            f"  🏋️  Antrenman sayısı : {len(ant_hafta)} / 7 gün",
            f"      Toplam set       : {toplam_set}",
            f"      Toplam hacim     : {toplam_hacim:.0f} kg",
            f"      Yakılan kalori   : ~{toplam_kalori_yakim:.0f} kcal",
            f"  🥗 Beslenme kaydı   : {len(besl_hafta)} gün",
            f"      Ortalama kalori  : {ort_kalori_alim:.0f} kcal/gün",
            f"      Ortalama protein : {ort_protein:.0f} g/gün",
        ]
        if kilo_degisim is not None:
            isaret = "+" if kilo_degisim >= 0 else ""
            satirlar.append(f"  ⚖️  Kilo değişimi    : {isaret}{kilo_degisim} kg")
        satirlar.append(f"  🔥 Streak           : {sporcu.streak} gün")
        return "\n".join(satirlar)

    # ─── Performans ────────────────────────────────────────────
    def performans_analizi(self, sporcu: Sporcu) -> str:
        if not sporcu.antrenmanlar:
            return "Henüz antrenman verisi yok."

        # Egzersiz başına PR (en yüksek ağırlık)
        pr_tablosu: dict[str, float] = {}
        kategori_sayim: dict[str, int] = {}
        kas_sayim: dict[str, int] = {}

        for ant in sporcu.antrenmanlar:
            for kayit in ant.kayitlar:
                ad = kayit.egzersiz.ad
                kategori_sayim[kayit.egzersiz.kategori] = (
                    kategori_sayim.get(kayit.egzersiz.kategori, 0) + 1
                )
                kas_sayim[kayit.egzersiz.hedef_kas] = (
                    kas_sayim.get(kayit.egzersiz.hedef_kas, 0) + 1
                )
                for s in kayit.setler:
                    if s.agirlik > pr_tablosu.get(ad, 0):
                        pr_tablosu[ad] = s.agirlik

        en_cok_kategori = max(kategori_sayim.items(), key=lambda x: x[1]) \
            if kategori_sayim else ("-", 0)
        en_cok_kas = max(kas_sayim.items(), key=lambda x: x[1]) \
            if kas_sayim else ("-", 0)

        satirlar = [
            "🎯 Performans Analizi",
            "─" * 40,
            f"  Toplam antrenman   : {len(sporcu.antrenmanlar)}",
            f"  En sık kategori    : {en_cok_kategori[0]} ({en_cok_kategori[1]} egzersiz)",
            f"  En sık kas grubu   : {en_cok_kas[0]} ({en_cok_kas[1]} egzersiz)",
            "",
            "🏆 Kişisel Rekorlar (PR):",
        ]
        if pr_tablosu:
            for ad, agirlik in sorted(
                pr_tablosu.items(), key=lambda x: x[1], reverse=True
            )[:10]:
                if agirlik > 0:
                    satirlar.append(f"   • {ad:30s} {agirlik:.1f} kg")
        else:
            satirlar.append("   (henüz kayıt yok)")
        return "\n".join(satirlar)

    # ─── Streak ────────────────────────────────────────────────
    def streak_hesapla(self, sporcu: Sporcu) -> int:
        """Antrenman tarihlerine göre güncel streak'i yeniden hesaplar."""
        if not sporcu.antrenmanlar:
            return 0
        tarihler = sorted({a.tarih for a in sporcu.antrenmanlar})
        try:
            son = date.fromisoformat(tarihler[-1])
        except ValueError:
            return 0
        bugun = date.today()
        if (bugun - son).days > 1:
            return 0

        streak = 1
        beklenen = son
        for t_str in reversed(tarihler[:-1]):
            try:
                t = date.fromisoformat(t_str)
            except ValueError:
                continue
            beklenen_onceki = beklenen - timedelta(days=1)
            if t == beklenen_onceki:
                streak += 1
                beklenen = t
            elif t == beklenen:
                continue
            else:
                break
        return streak

    # ─── Yardımcı ──────────────────────────────────────────────
    @staticmethod
    def _tarih_aralikta(t_str: str, bas: date, son: date) -> bool:
        try:
            t = date.fromisoformat(t_str)
        except ValueError:
            return False
        return bas <= t <= son
