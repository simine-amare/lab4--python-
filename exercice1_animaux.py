class Animal:
    def parler(self) -> str:
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self) -> str:
        return "Ouaf !"


class Chat(Animal):
    def parler(self) -> str:
        return "Miaou !"


# Extension 1 : Nouvelle sous-classe Vache
class Vache(Animal):
    def parler(self) -> str:
        return "Meuh !"


# Extension 3 : Duck Typing (n'hérite pas d'Animal, mais possède parler())
class Robot:
    def parler(self) -> str:
        return "Bip boup ! Je suis un robot."


def faire_parler(entite):
    print(entite.parler())


if __name__ == "__main__":
    # Extension 2 : Collection hétérogène d'animaux et d'un robot
    intervenants = [Chien(), Chat(), Vache(), Chien(), Robot()]

    for obj in intervenants:
        faire_parler(obj)