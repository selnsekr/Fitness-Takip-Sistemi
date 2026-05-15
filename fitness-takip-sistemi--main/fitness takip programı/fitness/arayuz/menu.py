"""İnteraktif CLI menüsü."""

from __future__ import annotations
from datetime import date, datetime
from typing import Callable

from ..modeller import (
    Sporcu, Antrenman, Set, Beslenme, Ogun, Yiyecek,
    Hedef, Program, Hatirlatma,
)
from ..servisler import (
    VeriYoneticisi, EgzersizKutuphanesi,
    GamificationServisi, AnalizServisi, OneriServisi,
)


# ─── Yardımcı giriş fonksiyonları ─────────────────────────────────────
def _input(soru: str) -> str:
    return input(soru).strip()


def _input_int(soru: str, varsayilan: int | None = None) -> int:
    while True:
        cevap = _input(soru)
        if not cevap and varsayilan is not None:
            return varsayilan
        try:
            return int(cevap)
        except ValueError:
            print("⚠️  Lütfen geçerli bir tam sayı girin.")


def _input_float(soru: str, varsayilan: float | None = None) -> float:
    while True:
        cevap = _input(soru).replace(",", ".")
        if not cevap and varsayilan is not None:
            return varsayilan
        try:
            return float(cevap)
        except ValueError:
            print("⚠️  Lütfen geçerli bir sayı girin.")


def _input_secim(soru: str, secenekler: tuple[str, ...]) -> str:
    print(f"   Seçenekler: {', '.join(secenekler)}")
    while True:
        cevap = _input(soru).lower()
        if cevap in secenekler:
            return cevap
        print(f"⚠️  Geçerli seçenek girin: {', '.join(secenekler)}")


def _onay(soru: str) -> bool:
    cevap = _input(f"{soru} (e/h): ").lower()
    return cevap in ("e", "evet", "y", "yes")


def _baslik(metin: str, genislik: int = 60) -> str:
    return f"\n{'═' * genislik}\n  {metin}\n{'═' * genislik}"


# ═══════════════════════════════════════════════════════════════════
class MenuUygulamasi:
    """CLI menü orkestratörü."""

    def __init__(self) -> None:
        self.veri = VeriYoneticisi()
        self.kutuphane = EgzersizKutuphanesi()
        self.gam = GamificationServisi()
        self.analiz = AnalizServisi()
        self.oneri = OneriServisi()
        self.aktif_sporcu: Sporcu | None = None

    # ─── Ana giriş döngüsü ────────────────────────────────────
    def calistir(self) -> None:
        print(_baslik("🏋️  FITNESS TAKİP SİSTEMİ  🏋️"))
        while True:
            if self.aktif_sporcu is None:
                if not self._giris_menusu():
                    break
            else:
                if not self._ana_menu():
                    self.aktif_sporcu = None
        print("\n👋 Görüşmek üzere! Hadi yarın da çalış!\n")

    # ─── Giriş menüsü ─────────────────────────────────────────
    def _giris_menusu(self) -> bool:
        print(_baslik("Giriş"))
        print("  1) Mevcut sporcu seç")
        print("  2) Yeni sporcu kaydı")
        print("  3) Sporcu sil")
        print("  4) Tüm sporcuları listele")
        print("  0) Çıkış")
        secim = _input("\nSeçim: ")

        if secim == "1":
            self._sporcu_sec()
        elif secim == "2":
            self._sporcu_kayit()
        elif secim == "3":
            self._sporcu_sil()
        elif secim == "4":
            self._sporcular_listele()
        elif secim == "0":
            return False
        else:
            print("⚠️  Geçersiz seçim.")
        return True

    def _sporcu_kayit(self) -> None:
        print(_baslik("Yeni Sporcu Kaydı"))
        kullanici_adi = _input("Kullanıcı adı: ")
        if not kullanici_adi:
            print("⚠️  Kullanıcı adı boş olamaz.")
            return
        if self.veri.sporcu_getir(kullanici_adi):
            print(f"⚠️  '{kullanici_adi}' zaten kullanılıyor.")
            return
        ad = _input("Ad Soyad: ")
        yas = _input_int("Yaş: ")
        cinsiyet = _input_secim("Cinsiyet: ", ("erkek", "kadin"))
        boy = _input_float("Boy (cm): ")
        kilo = _input_float("Kilo (kg): ")
        print("Aktivite seviyesi:")
        aktivite = _input_secim(
            "  Seviye: ",
            ("sedanter", "hafif", "orta", "yuksek", "ekstrem"),
        )

        try:
            sporcu = Sporcu(kullanici_adi, ad, yas, cinsiyet, boy, kilo, aktivite)
            self.veri.sporcu_ekle(sporcu)
            sporcu.kilo_kaydet(kilo)
            self.veri.kaydet()
            print(f"\n✅ '{kullanici_adi}' kaydedildi!")
            print(sporcu.profil_ozeti())
        except (ValueError, KeyError) as e:
            print(f"⚠️  Hata: {e}")

    def _sporcu_sec(self) -> None:
        sporcular = self.veri.tum_sporcular()
        if not sporcular:
            print("ℹ️  Henüz kayıtlı sporcu yok. Önce kayıt olun.")
            return
        print(_baslik("Sporcu Seçimi"))
        for i, s in enumerate(sporcular, 1):
            print(f"  {i}) {s.kullanici_adi:15s} — {s.ad}")
        secim = _input_int("\nNumara seç (0 = iptal): ", 0)
        if 1 <= secim <= len(sporcular):
            self.aktif_sporcu = sporcular[secim - 1]
            print(f"\n✅ Hoş geldin, {self.aktif_sporcu.ad}!")
            print(self.aktif_sporcu.profil_ozeti())
            self._hatirlatma_kontrol()

    def _sporcu_sil(self) -> None:
        sporcular = self.veri.tum_sporcular()
        if not sporcular:
            print("ℹ️  Silinecek sporcu yok.")
            return
        print(_baslik("Sporcu Sil"))
        for i, s in enumerate(sporcular, 1):
            print(f"  {i}) {s.kullanici_adi}")
        secim = _input_int("Numara (0 = iptal): ", 0)
        if 1 <= secim <= len(sporcular):
            sp = sporcular[secim - 1]
            if _onay(f"'{sp.kullanici_adi}' silinsin mi?"):
                self.veri.sporcu_sil(sp.kullanici_adi)
                print("✅ Silindi.")

    def _sporcular_listele(self) -> None:
        sporcular = self.veri.tum_sporcular()
        if not sporcular:
            print("ℹ️  Henüz sporcu yok.")
            return
        print(_baslik("Tüm Sporcular"))
        for s in sporcular:
            print(s.profil_ozeti())
            print()

    def _hatirlatma_kontrol(self) -> None:
        if not self.aktif_sporcu:
            return
        yaklasanlar = [
            h for h in self.aktif_sporcu.hatirlatmalar
            if h.aktif and h.yaklasiyor_mu(esik_dk=120)
        ]
        if yaklasanlar:
            print("\n🔔 Yaklaşan hatırlatmalar:")
            for h in yaklasanlar:
                print(f"   • {h}")

    # ─── Ana menü ─────────────────────────────────────────────
    def _ana_menu(self) -> bool:
        s = self.aktif_sporcu
        assert s is not None
        print(_baslik(f"Ana Menü — {s.ad} (XP: {s.xp}, Lv {s.seviye})"))
        secenekler: dict[str, tuple[str, Callable[[], None]]] = {
            "1": ("👤 Profil & Hesaplamalar", self._menu_profil),
            "2": ("🎯 Hedef Yönetimi",         self._menu_hedef),
            "3": ("🏋️  Antrenman",              self._menu_antrenman),
            "4": ("🥗 Beslenme",               self._menu_beslenme),
            "5": ("📋 Program",                self._menu_program),
            "6": ("⚖️  Kilo / Ölçü Takibi",    self._menu_takip),
            "7": ("🔔 Hatırlatma",             self._menu_hatirlatma),
            "8": ("📊 Analiz & Rapor",         self._menu_analiz),
            "9": ("🏆 Gamification",           self._menu_gamification),
            "10": ("💡 Günlük Öneri",          self._menu_oneri),
            "0": ("⏏  Çıkış yap (kullanıcı değiştir)", lambda: None),
        }
        for kod, (etiket, _) in secenekler.items():
            print(f"  {kod}) {etiket}")
        secim = _input("\nSeçim: ")

        if secim == "0":
            self.veri.kaydet()
            return False
        eylem = secenekler.get(secim)
        if eylem:
            try:
                eylem[1]()
            except Exception as e:
                print(f"⚠️  Hata: {e}")
            self.veri.kaydet()
        else:
            print("⚠️  Geçersiz seçim.")
        return True

    # ─── Profil ───────────────────────────────────────────────
    def _menu_profil(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        print(_baslik("Profil"))
        print(s.profil_ozeti())
        print(f"\n  Hedef kalori : {s.hedef_kalori():.0f} kcal/gün")
        if s.hedef:
            print(f"  Hedef        : {s.hedef}")
            print(f"  İlerleme     : %{s.hedef.ilerleme_yuzdesi(s.kilo_kg)}")
        if _onay("\nProfili güncellemek ister misin?"):
            yeni_kilo = _input_float(
                f"Kilo (kg) [{s.kilo_kg}]: ", s.kilo_kg)
            yeni_aktivite = _input_secim(
                f"Aktivite [{s.aktivite_seviyesi}]: ",
                ("sedanter", "hafif", "orta", "yuksek", "ekstrem"),
            )
            s.kilo_kg = yeni_kilo
            s.aktivite_seviyesi = yeni_aktivite
            s.kilo_kaydet(yeni_kilo)
            self.gam.xp_ver(s, "kilo_kaydi")
            print("✅ Güncellendi.")

    # ─── Hedef ────────────────────────────────────────────────
    def _menu_hedef(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        print(_baslik("Hedef"))
        if s.hedef:
            print(f"Mevcut: {s.hedef}")
            print(f"İlerleme: %{s.hedef.ilerleme_yuzdesi(s.kilo_kg)}")
        else:
            print("Henüz hedef belirlenmemiş.")
        print("\n  1) Hedef belirle/değiştir")
        print("  2) Hedef kaldır")
        print("  3) Hedef bazlı kalori önerisi")
        print("  4) Hedef bazlı makro önerisi")
        print("  5) Hedef bazlı antrenman önerisi")
        print("  0) Geri")
        secim = _input("Seçim: ")
        if secim == "1":
            self._hedef_belirle()
        elif secim == "2":
            s.hedef = None
            print("✅ Hedef kaldırıldı.")
        elif secim == "3":
            print(self.oneri.kalori_onerisi(s))
        elif secim == "4":
            print(self.oneri.makro_onerisi(s))
        elif secim == "5":
            print(self.oneri.antrenman_onerisi(s))

    def _hedef_belirle(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        tip = _input_secim(
            "Hedef tipi: ",
            ("kilo_verme", "kas_kazanma", "formda_kalma"),
        )
        hedef_kilo = _input_float("Hedef kilo (kg): ")
        sure = _input_int("Süre (hafta): ", 12)
        try:
            s.hedef = Hedef(tip, s.kilo_kg, hedef_kilo, sure)
            kazanilan = self.gam.hedef_sonrasi_kontrol(s)
            self.gam.xp_ver(s, "hedef_belirleme")
            print(f"\n✅ Hedef belirlendi: {s.hedef}")
            print(f"   Önerilen haftalık değişim: {s.hedef.haftalik_degisim:+.2f} kg")
            self._rozet_bildir(kazanilan)
        except ValueError as e:
            print(f"⚠️  {e}")

    # ─── Antrenman ────────────────────────────────────────────
    def _menu_antrenman(self) -> None:
        print(_baslik("Antrenman"))
        print("  1) Yeni antrenman ekle")
        print("  2) Antrenmanları listele")
        print("  3) Egzersiz kütüphanesini görüntüle")
        print("  4) Kütüphaneye yeni egzersiz ekle")
        print("  0) Geri")
        secim = _input("Seçim: ")
        if secim == "1":
            self._antrenman_ekle()
        elif secim == "2":
            self._antrenman_listele()
        elif secim == "3":
            self._kutuphane_goster()
        elif secim == "4":
            self._kutuphaneye_egzersiz_ekle()

    def _antrenman_ekle(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        tarih = _input(f"Tarih (YYYY-MM-DD) [bugün]: ") or date.today().isoformat()
        notlar = _input("Notlar (opsiyonel): ")
        antrenman = Antrenman(tarih=tarih, notlar=notlar)

        while True:
            print("\n— Egzersiz ekle (egzersiz adı yazın, 'bitir' = bitir, 'liste' = göster):")
            ad = _input("Egzersiz: ")
            if ad.lower() == "bitir":
                break
            if ad.lower() == "liste":
                print(self.kutuphane.listele())
                continue
            egz = self.kutuphane.ada_gore_bul(ad)
            if not egz:
                print(f"⚠️  '{ad}' kütüphanede yok. Kütüphaneye ekleyebilirsin (menü 3.4).")
                continue

            setler: list[Set] = []
            set_sayisi = _input_int("Set sayısı: ")
            for i in range(set_sayisi):
                tekrar = _input_int(f"  Set {i+1} tekrar: ")
                agirlik = _input_float(f"  Set {i+1} ağırlık (kg, 0=vücut): ", 0.0)
                setler.append(Set(tekrar, agirlik))
            sure = _input_int("  Bu egzersiz kaç dakika sürdü?: ", 10)
            antrenman.egzersiz_ekle(egz, setler, sure)
            print(f"   ✅ {egz.ad}: {set_sayisi} set eklendi.")

        if not antrenman.kayitlar:
            print("ℹ️  Hiç egzersiz eklenmedi, antrenman kaydedilmedi.")
            return

        s.antrenman_ekle(antrenman)
        self.gam.xp_ver(s, "antrenman")
        kazanilan = self.gam.antrenman_sonrasi_kontrol(s)
        print(f"\n✅ Antrenman kaydedildi: {antrenman.ozet()}")
        print(f"   Yakılan kalori: ~{antrenman.yakilan_kalori(s.kilo_kg):.0f} kcal")
        print(f"   +{self.gam.XP_TABLOSU['antrenman']} XP | Streak: {s.streak} gün")
        self._rozet_bildir(kazanilan)

    def _antrenman_listele(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        if not s.antrenmanlar:
            print("ℹ️  Henüz antrenman yok.")
            return
        print(_baslik("Antrenmanlar"))
        for i, a in enumerate(reversed(s.antrenmanlar[-20:]), 1):
            print(f"  {i:2d}. {a.ozet()}")
            for kayit in a.kayitlar:
                set_str = ", ".join(str(st) for st in kayit.setler)
                print(f"      • {kayit.egzersiz.ad}: {set_str}")
            if a.notlar:
                print(f"      📝 {a.notlar}")

    def _kutuphane_goster(self) -> None:
        print(_baslik("Egzersiz Kütüphanesi"))
        print(self.kutuphane.listele())

    def _kutuphaneye_egzersiz_ekle(self) -> None:
        from ..modeller import Egzersiz
        ad = _input("Egzersiz adı: ")
        kategori = _input_secim("Kategori: ", Egzersiz.KATEGORILER)
        kas = _input_secim("Hedef kas: ", Egzersiz.KAS_GRUPLARI)
        aciklama = _input("Açıklama (opsiyonel): ")
        met = _input_float("MET değeri [6.0]: ", 6.0)
        try:
            self.kutuphane.egzersiz_ekle(
                Egzersiz(ad, kategori, kas, aciklama, met)
            )
            print(f"✅ '{ad}' kütüphaneye eklendi.")
        except ValueError as e:
            print(f"⚠️  {e}")

    # ─── Beslenme ─────────────────────────────────────────────
    def _menu_beslenme(self) -> None:
        print(_baslik("Beslenme"))
        print("  1) Bugüne öğün ekle")
        print("  2) Beslenme geçmişi")
        print("  3) Su tüketimi ekle")
        print("  4) Makro önerisi")
        print("  0) Geri")
        secim = _input("Seçim: ")
        if secim == "1":
            self._beslenme_ekle()
        elif secim == "2":
            self._beslenme_listele()
        elif secim == "3":
            self._su_ekle()
        elif secim == "4":
            assert self.aktif_sporcu is not None
            print(self.oneri.makro_onerisi(self.aktif_sporcu))

    def _bugunki_beslenme(self) -> Beslenme:
        s = self.aktif_sporcu
        assert s is not None
        bugun = date.today().isoformat()
        for b in s.beslenmeler:
            if b.tarih == bugun:
                return b
        yeni = Beslenme(tarih=bugun)
        s.beslenme_ekle(yeni)
        return yeni

    def _beslenme_ekle(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        besl = self._bugunki_beslenme()
        ogun_adi = _input_secim(
            "Öğün: ", ("kahvalti", "ogle", "aksam", "ara"),
        )
        # Aynı isimde öğün varsa onu kullan
        ogun = next((o for o in besl.ogunler if o.ad == ogun_adi), None)
        if ogun is None:
            ogun = Ogun(ad=ogun_adi)
            besl.ogun_ekle(ogun)

        while True:
            print("\n— Yiyecek ekle ('bitir' = bitir):")
            ad = _input("Yiyecek adı: ")
            if not ad or ad.lower() == "bitir":
                break
            miktar = _input_float("Miktar (g): ")
            protein = _input_float("Protein (g): ")
            karb = _input_float("Karbonhidrat (g): ")
            yag = _input_float("Yağ (g): ")
            kalori = _input_float("Kalori (kcal) [auto = 0]: ", 0.0)
            if kalori == 0:
                kalori = protein * 4 + karb * 4 + yag * 9
            ogun.yiyecek_ekle(Yiyecek(ad, miktar, protein, karb, yag, kalori))
            print(f"   ✅ {ad} eklendi ({kalori:.0f} kcal)")

        self.gam.xp_ver(s, "beslenme_kaydi")
        kazanilan = self.gam.beslenme_sonrasi_kontrol(s)
        print(f"\n✅ {ogun_adi} güncellendi. Bugün toplam: {besl.toplam_kalori:.0f} kcal")
        self._rozet_bildir(kazanilan)

    def _beslenme_listele(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        if not s.beslenmeler:
            print("ℹ️  Henüz beslenme kaydı yok.")
            return
        print(_baslik("Beslenme Geçmişi (son 14 gün)"))
        for b in s.beslenmeler[-14:]:
            print(f"  {b.ozet()}")
            for o in b.ogunler:
                print(f"    └─ {o}")

    def _su_ekle(self) -> None:
        besl = self._bugunki_beslenme()
        litre = _input_float("Eklenecek su (litre): ")
        besl.su_ekle(litre)
        print(f"✅ Toplam: {besl.su_litre:.2f} L")

    # ─── Program ──────────────────────────────────────────────
    def _menu_program(self) -> None:
        print(_baslik("Program"))
        print("  1) Yeni program oluştur")
        print("  2) Programları görüntüle")
        print("  3) Programa egzersiz ekle")
        print("  0) Geri")
        secim = _input("Seçim: ")
        if secim == "1":
            self._program_olustur()
        elif secim == "2":
            self._programlari_goster()
        elif secim == "3":
            self._programa_egzersiz_ekle()

    def _program_olustur(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        ad = _input("Program adı: ")
        aciklama = _input("Açıklama: ")
        s.program_ekle(Program(ad, aciklama))
        print(f"✅ '{ad}' programı oluşturuldu.")

    def _programlari_goster(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        if not s.programlar:
            print("ℹ️  Program yok.")
            return
        for p in s.programlar:
            print()
            print(p.haftalik_ozet())

    def _programa_egzersiz_ekle(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        if not s.programlar:
            print("ℹ️  Önce bir program oluştur.")
            return
        for i, p in enumerate(s.programlar, 1):
            print(f"  {i}) {p.ad}")
        idx = _input_int("Program no: ") - 1
        if not (0 <= idx < len(s.programlar)):
            print("⚠️  Geçersiz numara.")
            return
        gun = _input_secim("Gün: ", Program.GUNLER)
        ad = _input("Egzersiz adı: ")
        s.programlar[idx].gune_ekle(gun, ad)
        print(f"✅ {gun} günü '{ad}' eklendi.")

    # ─── Takip ────────────────────────────────────────────────
    def _menu_takip(self) -> None:
        print(_baslik("Kilo / Ölçü Takibi"))
        print("  1) Kilo + ölçü kaydı")
        print("  2) Geçmiş kayıtlar")
        print("  0) Geri")
        secim = _input("Seçim: ")
        if secim == "1":
            self._olcum_ekle()
        elif secim == "2":
            self._olcumleri_goster()

    def _olcum_ekle(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        kilo = _input_float(f"Kilo (kg) [{s.kilo_kg}]: ", s.kilo_kg)
        bel = _input_float("Bel çevresi (cm, 0 = atla): ", 0.0)
        gogus = _input_float("Göğüs çevresi (cm, 0 = atla): ", 0.0)
        kalca = _input_float("Kalça çevresi (cm, 0 = atla): ", 0.0)

        olculer = {}
        if bel > 0: olculer["bel"] = bel
        if gogus > 0: olculer["gogus"] = gogus
        if kalca > 0: olculer["kalca"] = kalca

        s.kilo_kaydet(kilo, **olculer)
        self.gam.xp_ver(s, "kilo_kaydi")
        kazanilan = self.gam.hedef_basari_kontrol(s)
        print(f"✅ Kayıt eklendi. Mevcut BMI: {s.bmi()} ({s.bmi_kategori()})")
        if s.hedef:
            print(f"   Hedef ilerleme: %{s.hedef.ilerleme_yuzdesi(s.kilo_kg)}")
        self._rozet_bildir(kazanilan)

    def _olcumleri_goster(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        if not s.takip.kayitlar:
            print("ℹ️  Kayıt yok.")
            return
        print(_baslik("Geçmiş Ölçüler"))
        print(f"  {'Tarih':12s} {'Kilo':>7s} {'Bel':>7s} {'Göğüs':>7s} {'Kalça':>7s}")
        for k in s.takip.kayitlar:
            print(
                f"  {k.tarih:12s} {k.kilo:>7.1f} "
                f"{(k.bel or 0):>7.1f} {(k.gogus or 0):>7.1f} {(k.kalca or 0):>7.1f}"
            )
        deg = s.takip.kilo_degisimi(30)
        if deg is not None:
            print(f"\n  Son 30 günde değişim: {deg:+.2f} kg")

    # ─── Hatırlatma ───────────────────────────────────────────
    def _menu_hatirlatma(self) -> None:
        print(_baslik("Hatırlatmalar"))
        print("  1) Yeni hatırlatma")
        print("  2) Hatırlatmaları listele")
        print("  3) Hatırlatmayı sil")
        print("  4) Aç/Kapa")
        print("  0) Geri")
        secim = _input("Seçim: ")
        if secim == "1":
            self._hatirlatma_ekle()
        elif secim == "2":
            self._hatirlatmalari_goster()
        elif secim == "3":
            self._hatirlatma_sil()
        elif secim == "4":
            self._hatirlatma_toggle()

    def _hatirlatma_ekle(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        mesaj = _input("Mesaj: ")
        saat = _input("Saat (HH:MM): ")
        tip = _input_secim("Tip: ", Hatirlatma.TIPLER)
        try:
            datetime.strptime(saat, "%H:%M")
        except ValueError:
            print("⚠️  Saat formatı geçersiz.")
            return
        s.hatirlatma_ekle(Hatirlatma(mesaj, saat, tip))
        print("✅ Eklendi.")

    def _hatirlatmalari_goster(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        if not s.hatirlatmalar:
            print("ℹ️  Hatırlatma yok.")
            return
        for i, h in enumerate(s.hatirlatmalar, 1):
            print(f"  {i}) {h}")

    def _hatirlatma_sil(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        self._hatirlatmalari_goster()
        if not s.hatirlatmalar:
            return
        idx = _input_int("Numara (0 = iptal): ", 0) - 1
        if 0 <= idx < len(s.hatirlatmalar):
            silinen = s.hatirlatmalar.pop(idx)
            print(f"✅ Silindi: {silinen.mesaj}")

    def _hatirlatma_toggle(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        self._hatirlatmalari_goster()
        if not s.hatirlatmalar:
            return
        idx = _input_int("Numara (0 = iptal): ", 0) - 1
        if 0 <= idx < len(s.hatirlatmalar):
            h = s.hatirlatmalar[idx]
            h.aktif = not h.aktif
            print(f"✅ Yeni durum: {'aktif' if h.aktif else 'pasif'}")

    # ─── Analiz ───────────────────────────────────────────────
    def _menu_analiz(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        # Streak'i taze değere senkronize et
        s.streak = self.analiz.streak_hesapla(s) or s.streak

        print(_baslik("Analiz & Rapor"))
        print("  1) Bugünün raporu")
        print("  2) Haftalık rapor")
        print("  3) Performans analizi (PR'lar)")
        print("  0) Geri")
        secim = _input("Seçim: ")
        if secim == "1":
            print(self.analiz.gunluk_rapor(s))
        elif secim == "2":
            print(self.analiz.haftalik_rapor(s))
        elif secim == "3":
            print(self.analiz.performans_analizi(s))

    # ─── Gamification ─────────────────────────────────────────
    def _menu_gamification(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        print(_baslik("Gamification"))
        print(f"  ⭐ Seviye  : {s.seviye}")
        print(f"  ✨ XP      : {s.xp}")
        sonraki = self.gam.XP_SEVIYE_ESIK * s.seviye
        kalan = sonraki - s.xp
        print(f"  Sonraki seviyeye: {kalan} XP daha")
        print(f"  🔥 Streak  : {s.streak} gün")
        print(f"\n🏆 Rozetler ({len(s.rozetler)}/{len(self.gam.ROZETLER)}):")
        if not s.rozetler:
            print("   (henüz rozet yok — bir antrenman ekleyerek başlayabilirsin)")
        for r in s.rozetler:
            print(f"   • {self.gam.rozet_aciklamasi(r)}")

    # ─── Öneri ────────────────────────────────────────────────
    def _menu_oneri(self) -> None:
        s = self.aktif_sporcu
        assert s is not None
        print(_baslik("💡 Bugün için Öneri"))
        print(self.oneri.gunluk_oneri(s))
        print()
        print(self.oneri.kalori_onerisi(s))
        print()
        print(self.oneri.antrenman_onerisi(s))

    # ─── Yardımcı: rozet bildirimi ────────────────────────────
    def _rozet_bildir(self, kazanilan: list[str]) -> None:
        if not kazanilan:
            return
        print("\n🎉 Yeni rozet kazandın!")
        for r in kazanilan:
            print(f"   {self.gam.rozet_aciklamasi(r)}")
