from abc import ABC, abstractmethod
import math
import unittest


# Extension 2 : Mixin pour gérer la couleur
class ColorMixin:
    def __init__(self, couleur: str = "Aucune", *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.couleur = couleur

    def info_couleur(self) -> str:
        return f"[Couleur : {self.couleur}]"


class Forme(ABC):
    @abstractmethod
    def aire(self) -> float:
        pass

    def __str__(self) -> str:
        base = f"{self.__class__.__name__} – aire : {self.aire():.2f}"
        if hasattr(self, "couleur"):
            return f"{base} {self.info_couleur()}"
        return base


class Cercle(ColorMixin, Forme):
    def __init__(self, rayon: float, couleur: str = "Rouge"):
        super().__init__(couleur=couleur)
        self.rayon = rayon

    def aire(self) -> float:
        return math.pi * (self.rayon ** 2)


class Rectangle(ColorMixin, Forme):
    def __init__(self, largeur: float, hauteur: float, couleur: str = "Bleu"):
        super().__init__(couleur=couleur)
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self) -> float:
        return self.largeur * self.hauteur


# Extension 1 : Classe Carre dérivée de Rectangle
class Carre(Rectangle):
    def __init__(self, cote: float, couleur: str = "Vert"):
        if cote <= 0:
            raise ValueError("Le côté d'un carré doit être strictement positif.")
        super().__init__(largeur=cote, hauteur=cote, couleur=couleur)


class Triangle(ColorMixin, Forme):
    def __init__(self, base: float, hauteur: float, couleur: str = "Jaune"):
        super().__init__(couleur=couleur)
        self.base = base
        self.hauteur = hauteur

    def aire(self) -> float:
        return 0.5 * self.base * self.hauteur


# Extension 3 : Tests unitaires intégrés
class TestFormes(unittest.TestCase):
    def test_aires(self):
        self.assertAlmostEqual(Cercle(3).aire(), math.pi * 9)
        self.assertEqual(Rectangle(4, 5).aire(), 20.0)
        self.assertEqual(Carre(4).aire(), 16.0)
        self.assertEqual(Triangle(6, 2).aire(), 6.0)


if __name__ == "__main__":
    formes = [
        Cercle(3, "Rouge"),
        Rectangle(4, 5, "Bleu"),
        Triangle(6, 2, "Jaune"),
        Carre(4, "Vert")
    ]

    for f in formes:
        print(f)

    # Lancement des tests unitaires
    unittest.main(argv=[''], exit=False)