import unittest
from paiements import CarteBancaire, PayPal, Crypto


class TestPaiements(unittest.TestCase):
    def test_carte_bancaire_valide(self):
        cb = CarteBancaire(150.0, "4974018502231237", "123")
        resultat = cb.payer()
        self.assertIn("150.00 €", resultat)
        self.assertIn("Carte Bancaire", resultat)

    def test_paypal_valide(self):
        pp = PayPal(75.5, "client@test.com", "token_abc123")
        resultat = pp.payer()
        self.assertIn("75.50 €", resultat)
        self.assertIn("PayPal", resultat)

    def test_crypto_valide(self):
        cr = Crypto(500.0, "0x71C7656EC7ab88b098defB751B7401B5f6d8976F", "ETH")
        resultat = cr.payer()
        self.assertIn("500.00 €", resultat)
        self.assertIn("Crypto ETH", resultat)

    def test_validations_erreurs(self):
        # Montant négatif
        with self.assertRaises(ValueError):
            PayPal(-10, "a@b.com", "tok")
        # Carte invalide (échec Luhn)
        with self.assertRaises(ValueError):
            CarteBancaire(50, "1234567890123456", "123")


if __name__ == "__main__":
    unittest.main()