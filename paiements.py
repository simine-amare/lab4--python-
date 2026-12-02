from abc import ABC, abstractmethod


def verifier_luhn(numero: str) -> bool:
    """Vérifie la validité d'un numéro de carte via l'algorithme de Luhn."""
    chiffres = [int(c) for c in numero.replace(" ", "") if c.isdigit()]
    if len(chiffres) < 13:
        return False
    somme = 0
    for i, chiffre in enumerate(reversed(chiffres)):
        if i % 2 == 1:
            chiffre *= 2
            if chiffre > 9:
                chiffre -= 9
        somme += chiffre
    return somme % 10 == 0


class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant du paiement doit être strictement positif.")
        self._montant = float(montant)

    @property
    def montant(self) -> float:
        return self._montant

    @abstractmethod
    def payer(self) -> str:
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        numero_propre = numero.replace(" ", "")
        if not verifier_luhn(numero_propre):
            raise ValueError("Numéro de carte bancaire invalide (échec Luhn).")
        if not (cvv.isdigit() and len(cvv) in (3, 4)):
            raise ValueError("Le CVV doit contenir 3 ou 4 chiffres.")
        self._numero = numero_propre
        self._cvv = cvv

    def payer(self) -> str:
        masque = "*" * (len(self._numero) - 4) + self._numero[-4:]
        return f"[Carte Bancaire {masque}] Paiement validé de {self._montant:.2f} €"


class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email or "." not in email:
            raise ValueError("Adresse e-mail PayPal invalide.")
        if not token.strip():
            raise ValueError("Le token d'API PayPal ne peut pas être vide.")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"[PayPal - {self._email}] Paiement validé de {self._montant:.2f} €"


class Crypto(Paiement):
    RESEAUX_AUTORISES = {"BTC", "ETH", "SOL", "USDT"}

    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        reseau_upper = reseau.upper()
        if reseau_upper not in self.RESEAUX_AUTORISES:
            raise ValueError(f"Réseau non supporté. Choisissez parmi : {self.RESEAUX_AUTORISES}")
        if len(wallet_id.strip()) < 8:
            raise ValueError("Identifiant de portefeuille trop court.")
        self._wallet_id = wallet_id
        self._reseau = reseau_upper

    def payer(self) -> str:
        apercu_wallet = f"{self._wallet_id[:6]}...{self._wallet_id[-4:]}"
        return f"[Crypto {self._reseau} - Wallet {apercu_wallet}] Transaction validée de {self._montant:.2f} €"


def traiter_paiements(liste_paiements: list[Paiement]):
    """Traite une collection hétérogène de paiements sans utiliser isinstance()."""
    for paiement in liste_paiements:
        print(paiement.payer())


if __name__ == "__main__":
    # Numéros de carte valides selon l'algorithme de Luhn
    paiements = [
        CarteBancaire(120.50, "4974018502231237", "452"),
        CarteBancaire(45.00, "4532015112830366", "123"),
        PayPal(89.99, "yasmine@example.com", "tok_live_987654321"),
        PayPal(15.00, "contact@boutique.ma", "tok_live_123456789"),
        Crypto(350.00, "0x71C7656EC7ab88b098defB751B7401B5f6d8976F", "ETH"),
        Crypto(1200.00, "bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh", "BTC")
    ]

    traiter_paiements(paiements)