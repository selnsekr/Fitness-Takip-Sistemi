"""Tema renkleri, font ve sabitler."""

from __future__ import annotations


# ─── Renk paleti (koyu tema temelli) ─────────────────────────
class Renk:
    # Arka planlar
    ARKAPLAN = "#0f1419"           # ana pencere
    YUZEY = "#1a2027"              # kartlar
    YUZEY_2 = "#222b35"            # ikinci seviye
    YUZEY_HOVER = "#2a3441"

    # Sidebar
    SIDEBAR = "#0a0e13"
    SIDEBAR_HOVER = "#1a2027"
    SIDEBAR_AKTIF = "#1e88e5"

    # Vurgu renkleri
    BIRINCIL = "#1e88e5"           # mavi
    BIRINCIL_HOVER = "#1976d2"
    IKINCIL = "#26c6da"            # cyan
    BASARI = "#43a047"
    UYARI = "#fb8c00"
    HATA = "#e53935"
    SARI = "#fdd835"
    MOR = "#ab47bc"

    # Metin
    METIN = "#e8eaed"
    METIN_SILIK = "#9aa0a6"
    METIN_KOYU = "#5f6368"

    # Çerçeve
    KENARLIK = "#2a3441"


# ─── Font tanımları ─────────────────────────────────────────
class Font:
    AILE = "Segoe UI"
    BUYUK_BASLIK = (AILE, 26, "bold")
    BASLIK = (AILE, 18, "bold")
    ALT_BASLIK = (AILE, 14, "bold")
    NORMAL = (AILE, 13)
    KUCUK = (AILE, 11)
    METRIK_DEGER = (AILE, 24, "bold")
    METRIK_ETIKET = (AILE, 11)


# ─── Boyutlar ────────────────────────────────────────────────
PENCERE_GENISLIK = 1280
PENCERE_YUKSEKLIK = 800
SIDEBAR_GENISLIK = 240
KOSE_YARICAP = 12
KOSE_YARICAP_KUCUK = 8


# ─── İkonlar (emoji) ─────────────────────────────────────────
class Ikon:
    DASHBOARD = "🏠"
    ANTRENMAN = "🏋️"
    BESLENME = "🥗"
    HEDEF = "🎯"
    PROGRAM = "📋"
    TAKIP = "⚖️"
    HATIRLATMA = "🔔"
    ANALIZ = "📊"
    ROZET = "🏆"
    PROFIL = "👤"
    CIKIS = "⏏"
    EKLE = "➕"
    SIL = "🗑"
    DUZENLE = "✏️"
    ATES = "🔥"
    YILDIZ = "⭐"
    XP = "✨"
