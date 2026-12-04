import os
import sys
from pathlib import Path
from math import sqrt


def tambah(a, b):
    return a + b


def sapa(nama):
    print("halo", nama)


def kosong():
    pass


class Hewan:
    def suara(self, keras):
        print("...")
        return "..."