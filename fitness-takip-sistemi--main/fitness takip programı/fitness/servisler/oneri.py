"""Hedef bazlı öneri servisi."""

from __future__ import annotations
from ..modeller import Sporcu


class OneriServisi:
    """Sporcunun hedefine göre antrenman ve beslenme önerileri sunar."""

    def kalori_onerisi(self, sporcu: Sporcu) -> str:
        bakim = sporcu.gunluk_kalori_ihtiyaci()
        hedef_kal = sporcu.hedef_kalori()
        satirlar = [
            f"📊 Bakım kalori   : {bakim:.0f} kcal",
            f"🎯 Hedef kalori   : {hedef_kal:.0f} kcal",
        ]
        if sporcu.hedef:
            fark = hedef_kal - bakim
            if fark < 0:
                satirlar.append(f"   → {abs(fark):.0f} kcal açık (kilo verme)")
            elif fark > 0:
                satirlar.append(f"   → {fark:.0f} kcal fazla (kas kazanma)")
        return "\n".join(satirlar)

    def makro_onerisi(self, sporcu: Sporcu) -> str:
        """Hedef tipine göre günlük makro önerisi (gram cinsinden)."""
        kal = sporcu.hedef_kalori()
        kilo = sporcu.kilo_kg

        if sporcu.hedef and sporcu.hedef.tip == "kas_kazanma":
            protein_g = kilo * 2.0
            yag_g = kilo * 1.0
        elif sporcu.hedef and sporcu.hedef.tip == "kilo_verme":
            protein_g = kilo * 2.2
            yag_g = kilo * 0.8
        else:
            protein_g = kilo * 1.6
            yag_g = kilo * 1.0

        protein_kal = protein_g * 4
        yag_kal = yag_g * 9
        karb_kal = max(0, kal - protein_kal - yag_kal)
        karb_g = karb_kal / 4

        return (
            f"🥗 Önerilen Günlük Makrolar ({kal:.0f} kcal hedefi için):\n"
            f"   • Protein      : {protein_g:.0f} g  ({protein_kal:.0f} kcal)\n"
            f"   • Karbonhidrat : {karb_g:.0f} g  ({karb_kal:.0f} kcal)\n"
            f"   • Yağ          : {yag_g:.0f} g  ({yag_kal:.0f} kcal)"
        )

    def antrenman_onerisi(self, sporcu: Sporcu) -> str:
        if not sporcu.hedef:
            return (
                "ℹ️  Henüz hedef belirlemedin. "
                "Hedef belirleyince sana özel öneriler sunulur."
            )

        tip = sporcu.hedef.tip
        if tip == "kilo_verme":
            return (
                "🔥 Kilo Verme Önerisi:\n"
                "   • Haftada 3-4 gün kuvvet + 2-3 gün kardiyo (yürüyüş/koşu/HIIT)\n"
                "   • Compound hareketlere ağırlık ver: Squat, Deadlift, Bench Press\n"
                "   • 20-30 dk HIIT veya 40-60 dk orta tempo kardiyo\n"
                "   • Kalori açığı sürdürülebilir olmalı (~500 kcal/gün)\n"
                "   • Protein alımını yüksek tut (kas kaybını engellemek için)"
            )
        if tip == "kas_kazanma":
            return (
                "💪 Kas Kazanma Önerisi:\n"
                "   • Haftada 4-5 gün kuvvet antrenmanı\n"
                "   • Push/Pull/Legs veya Upper/Lower split öneririz\n"
                "   • 8-12 tekrar aralığında, set başına yorgunluğa yakın\n"
                "   • Progressive overload: her hafta ağırlığı/tekrarı artır\n"
                "   • Kalori fazlası (~300 kcal) ve yüksek protein (2g/kg)"
            )
        return (
            "⚖️  Formda Kalma Önerisi:\n"
            "   • Haftada 3 gün kuvvet + 2-3 gün hafif kardiyo\n"
            "   • Mobilite ve esneklik çalışmalarını ihmal etme\n"
            "   • Kalori dengeli, protein yeterli (1.6 g/kg)\n"
            "   • Streak'i koru: tutarlılık her şeyden önemli"
        )

    def gunluk_oneri(self, sporcu: Sporcu) -> str:
        """Sporcunun mevcut durumuna bakarak motivasyonel öneri."""
        oneri_listesi = []

        if sporcu.streak == 0:
            oneri_listesi.append(
                "⏰ Bugün bir antrenman yapıp streak başlatmaya ne dersin?"
            )
        elif sporcu.streak >= 1:
            oneri_listesi.append(
                f"🔥 {sporcu.streak} günlük streak'in var! Devam et."
            )

        if not sporcu.hedef:
            oneri_listesi.append(
                "🎯 Henüz bir hedef belirlemedin. Hedef → menüden ekleyebilirsin."
            )

        bugun_iso = sporcu.son_aktivite_tarihi
        from datetime import date as _d
        bugun_tarihi = _d.today().isoformat()
        bugun_beslenme = any(b.tarih == bugun_tarihi for b in sporcu.beslenmeler)
        if not bugun_beslenme:
            oneri_listesi.append("🥗 Bugünkü öğünlerini henüz kaydetmedin.")

        if not oneri_listesi:
            oneri_listesi.append("🚀 Harika gidiyorsun, devam!")
        return "\n".join(oneri_listesi)
