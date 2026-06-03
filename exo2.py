# INF1007 — TP2 : SocialPoly 2026
# Exercice 02 : Héritage et polymorphisme — Createur et Moderateur


class Utilisateur:
    """Représente un membre ordinaire de la plateforme SocialPoly."""

    def __init__(self, nom: str, pseudo: str):
        self.nom = nom
        self.pseudo = pseudo

    def afficher_profil(self) -> str:
        return f"[Utilisateur] {self.pseudo} — {self.nom}"

    def __str__(self) -> str:
        return self.afficher_profil()


class Createur(Utilisateur):
    """
    Représente un créateur de contenu académique sur SocialPoly.
    Hérite de Utilisateur.
    """

    def __init__(self, nom: str, pseudo: str, specialite: str):
        """
        Initialise un Createur.

        Appelle le constructeur parent, puis initialise :
            - specialite  : domaine d'expertise du créateur
            - nb_publications : nombre de publications, initialisé à 0
        """
        # TODO
        pass

    def publier(self, titre: str) -> str:
        """
        Incrémente nb_publications de 1 et retourne :
            [PSEUDO] a publie : "TITRE" (TOTAL publication(s))
        """
        # TODO
        pass

    def afficher_profil(self) -> str:
        """
        Redéfinit afficher_profil(). Retourne :
            [Createur] PSEUDO — NOM | Specialite : SPECIALITE | Publications : NB_PUBLICATIONS
        """
        # TODO
        pass


class Moderateur(Utilisateur):
    """
    Représente un modérateur de communauté sur SocialPoly.
    Hérite de Utilisateur.
    """

    def __init__(self, nom: str, pseudo: str, secteur: str):
        """
        Initialise un Moderateur.

        Appelle le constructeur parent, puis initialise :
            - secteur        : secteur thématique géré
            - nb_moderations : nombre de modérations, initialisé à 0
        """
        # TODO
        pass

    def moderer(self, pseudo_cible: str) -> str:
        """
        Incrémente nb_moderations de 1 et retourne :
            [PSEUDO] a modere l'utilisateur PSEUDO_CIBLE (TOTAL moderation(s))
        """
        # TODO
        pass

    def afficher_profil(self) -> str:
        """
        Redéfinit afficher_profil(). Retourne :
            [Moderateur] PSEUDO — NOM | Secteur : SECTEUR | Moderations : NB_MODERATIONS
        """
        # TODO
        pass


if __name__ == "__main__":
    # Lire N (nombre d'utilisateurs)
    # Pour chaque utilisateur :
    #   Lire TYPE (utilisateur | createur | moderateur)
    #   Lire NOM, PSEUDO
    #   Lire SPECIALITE si createur, SECTEUR si moderateur
    #   Créer l'objet correspondant
    #
    # Pour chaque utilisateur créé (dans l'ordre) :
    #   Afficher afficher_profil()
    #   Si Createur  : appeler publier("Premier article") et afficher le résultat
    #   Si Moderateur: appeler moderer("admin") et afficher le résultat

    # TODO
    pass
