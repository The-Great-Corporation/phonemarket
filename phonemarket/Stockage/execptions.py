class PhoneMarketError(Exception):
    """Erreur de base pour tout le domaine métier."""

class TelephoneIntrouvable(PhoneMarketError):
    def __init__(self, id_: int):
        super().__init__(f"Aucun téléphone avec l'id {id_}")

class DonneesInvalides(PhoneMarketError):
    pass