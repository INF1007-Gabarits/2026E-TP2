# INF1007 — TP2 : SocialPoly 2026
# Exercice 01 : Classe de base — Utilisateur


class Utilisateur:
    """Représente un membre de la plateforme SocialPoly."""

    def __init__(self, nom: str, pseudo: str, age: int, courriel: str):
        """
        Initialise un Utilisateur.

        Assigne nom et pseudo directement.
        Utilise les setters pour age et courriel (self.age = age, self.courriel = courriel)
        afin de déclencher les validations.

        Args:
            nom      : Nom complet de l'utilisateur.
            pseudo   : Identifiant de l'utilisateur.
            age      : Âge (doit être un entier >= 13).
            courriel : Adresse courriel (doit contenir exactement un @).
        """
        # TODO
        pass

    @property
    def age(self):
        """Retourne l'âge de l'utilisateur."""
        # TODO
        pass

    @age.setter
    def age(self, valeur):
        """
        Assigne l'âge après validation.

        Lève ValueError("Erreur - age invalide.") si valeur n'est pas un entier
        ou si valeur < 13.
        """
        # TODO
        pass

    @property
    def courriel(self):
        """Retourne l'adresse courriel de l'utilisateur."""
        # TODO
        pass

    @courriel.setter
    def courriel(self, valeur):
        """
        Assigne le courriel après validation.

        Lève ValueError("Erreur - courriel invalide.") si la chaîne ne contient
        pas exactement un @, ou si les parties avant/après le @ sont vides.
        """
        # TODO
        pass

    def est_adulte(self) -> bool:
        """
        Retourne True si l'utilisateur a 18 ans ou plus, False sinon.
        """
        # TODO
        pass

    def afficher_profil(self):
        """
        Affiche les informations du profil selon le format suivant :

            === Profil de PSEUDO ===
            Nom : NOM
            Age : AGE ans
            Courriel : COURRIEL
            Statut : Adulte   (ou Mineur)
        """
        # TODO
        pass


if __name__ == "__main__":
    # Lire les 4 données, une par ligne : nom, pseudo, age, courriel
    # Utiliser try/except pour capturer les ValueError levées par les setters
    # Valider l'âge en premier (conversion en int, puis assignation), puis le courriel
    # En cas d'erreur : afficher le message et terminer
    # En cas de succès : appeler afficher_profil()

    # TODO
    pass
