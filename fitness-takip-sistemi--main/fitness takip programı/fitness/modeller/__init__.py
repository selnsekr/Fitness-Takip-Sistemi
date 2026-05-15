"""Veri modelleri (OOP sınıfları)."""

from .egzersiz import Egzersiz
from .antrenman import Antrenman, Set
from .program import Program
from .hedef import Hedef
from .ogun import Ogun, Yiyecek
from .beslenme import Beslenme
from .hatirlatma import Hatirlatma
from .takip import Takip, OlcuKaydi
from .sporcu import Sporcu

__all__ = [
    "Egzersiz", "Antrenman", "Set", "Program", "Hedef",
    "Ogun", "Yiyecek", "Beslenme", "Hatirlatma",
    "Takip", "OlcuKaydi", "Sporcu",
]
