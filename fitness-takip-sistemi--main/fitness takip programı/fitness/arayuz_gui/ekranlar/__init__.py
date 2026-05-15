"""Ekran modülleri."""

from .temel import TemelEkran
from .dashboard import DashboardEkrani
from .antrenman import AntrenmanEkrani
from .beslenme import BeslenmeEkrani
from .hedef import HedefEkrani
from .program import ProgramEkrani
from .takip import TakipEkrani
from .hatirlatma import HatirlatmaEkrani
from .analiz import AnalizEkrani
from .rozetler import RozetEkrani
from .profil import ProfilEkrani

__all__ = [
    "TemelEkran",
    "DashboardEkrani", "AntrenmanEkrani", "BeslenmeEkrani",
    "HedefEkrani", "ProgramEkrani", "TakipEkrani",
    "HatirlatmaEkrani", "AnalizEkrani", "RozetEkrani", "ProfilEkrani",
]
