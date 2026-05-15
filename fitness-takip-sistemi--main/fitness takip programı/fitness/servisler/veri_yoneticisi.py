"""JSON tabanlı çoklu kullanıcı veri yöneticisi."""

from __future__ import annotations
import json
import os
from pathlib import Path
from typing import Any

from ..modeller import Sporcu


class VeriYoneticisi:
    """Tüm sporcuları tek bir JSON dosyasında saklar/okur."""

    VARSAYILAN_DOSYA = Path("data") / "data.json"

    def __init__(self, dosya_yolu: str | os.PathLike[str] | None = None) -> None:
        self.dosya_yolu = Path(dosya_yolu) if dosya_yolu else self.VARSAYILAN_DOSYA
        self.sporcular: dict[str, Sporcu] = {}
        self._yukle()

    # ─── Public API ────────────────────────────────────────────
    def sporcu_ekle(self, sporcu: Sporcu) -> None:
        if sporcu.kullanici_adi in self.sporcular:
            raise ValueError(f"'{sporcu.kullanici_adi}' kullanıcı adı zaten mevcut")
        self.sporcular[sporcu.kullanici_adi] = sporcu
        self.kaydet()

    def sporcu_sil(self, kullanici_adi: str) -> bool:
        if kullanici_adi in self.sporcular:
            del self.sporcular[kullanici_adi]
            self.kaydet()
            return True
        return False

    def sporcu_getir(self, kullanici_adi: str) -> Sporcu | None:
        return self.sporcular.get(kullanici_adi)

    def tum_sporcular(self) -> list[Sporcu]:
        return list(self.sporcular.values())

    def kaydet(self) -> None:
        self.dosya_yolu.parent.mkdir(parents=True, exist_ok=True)
        veri: dict[str, Any] = {
            "sporcular": {ad: s.to_dict() for ad, s in self.sporcular.items()},
        }
        with self.dosya_yolu.open("w", encoding="utf-8") as f:
            json.dump(veri, f, ensure_ascii=False, indent=2)

    # ─── Private ───────────────────────────────────────────────
    def _yukle(self) -> None:
        if not self.dosya_yolu.exists():
            return
        try:
            with self.dosya_yolu.open("r", encoding="utf-8") as f:
                veri = json.load(f)
            for ad, sporcu_dict in veri.get("sporcular", {}).items():
                self.sporcular[ad] = Sporcu.from_dict(sporcu_dict)
        except (json.JSONDecodeError, OSError) as e:
            print(f"⚠️  Veri dosyası okunamadı ({e}). Boş başlatılıyor.")
            self.sporcular = {}
