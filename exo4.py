# INF1007 — TP2 : SocialPoly 2026
# Exercice 04 : Réseau et méthodes de classe


class Utilisateur:
    """Représente un membre de la plateforme SocialPoly (version simplifiée)."""

    def __init__(self, nom: str, pseudo: str, age: int, courriel: str):
        self.nom = nom
        self.pseudo = pseudo
        self.age = age
        self.courriel = courriel

    def __str__(self) -> str:
        """Retourne : PSEUDO (NOM, AGE ans)"""
        # TODO
        pass

    @classmethod
    def depuis_csv(cls, ligne: str):
        """
        Méthode de classe — crée un Utilisateur à partir d'une chaîne CSV.

        La chaîne a le format : "nom,pseudo,age,courriel"
        L'âge doit être converti en entier.

        Args:
            ligne : Chaîne CSV à parser.

        Returns:
            Une nouvelle instance de Utilisateur.
        """
        # TODO
        pass


class Reseau:
    """Gère un ensemble de membres de la plateforme SocialPoly."""

    _nb_reseaux = 0  # Variable de classe : nombre total de réseaux créés

    def __init__(self, nom: str):
        """
        Initialise un Reseau.

        - Assigne self.nom
        - Initialise un dictionnaire vide self._utilisateurs (clé : pseudo)
        - Incrémente Reseau._nb_reseaux de 1
        """
        # TODO
        pass

    @staticmethod
    def valider_pseudo(pseudo: str) -> bool:
        """
        Méthode statique — valide un pseudo.

        Retourne True si :
            - La longueur est entre 3 et 20 caractères (inclus)
            - Tous les caractères sont des lettres, des chiffres ou des underscores (_)
        Retourne False sinon.
        """
        # TODO
        pass

    @staticmethod
    def valider_courriel(courriel: str) -> bool:
        """
        Méthode statique — valide une adresse courriel.

        Retourne True si :
            - La chaîne contient exactement un caractère @
            - La partie avant le @ est non vide
            - La partie après le @ est non vide
        Retourne False sinon.
        """
        # TODO
        pass

    def ajouter(self, utilisateur: Utilisateur) -> str:
        """
        Ajoute un utilisateur au réseau après validation.

        Retourne :
            "Erreur - pseudo invalide."      si valider_pseudo() est False
            "Erreur - courriel invalide."    si valider_courriel() est False
            "Erreur - pseudo deja utilise."  si le pseudo existe déjà dans le réseau
            "PSEUDO ajoute au reseau."       si l'ajout réussit
        """
        # TODO
        pass

    def trouver(self, pseudo: str):
        """
        Recherche un utilisateur par pseudo.

        Retourne l'objet Utilisateur correspondant, ou None si introuvable.
        """
        # TODO
        pass

    def afficher_stats(self):
        """
        Affiche les statistiques du réseau selon le format :

            === Stats du reseau NOM_RESEAU ===
            Nombre d'utilisateurs : N
            Reseaux crees : R

        où N est le nombre d'utilisateurs dans ce réseau
        et R est la valeur de Reseau._nb_reseaux.
        """
        # TODO
        pass


if __name__ == "__main__":
    # Lire NOM_RESEAU, créer un Reseau
    # Lire N_UTILISATEURS
    # Pour chaque ligne CSV : créer un Utilisateur avec depuis_csv(), appeler ajouter()
    #   et afficher le message retourné
    # Afficher "---"
    # Lire N_REQUETES
    # Pour chaque pseudo : appeler trouver()
    #   Si trouvé    : afficher "PSEUDO : str(utilisateur)"
    #   Si introuvable : afficher "PSEUDO : Utilisateur introuvable."
    # Afficher "---"
    # Appeler afficher_stats()

    # TODO
    pass
