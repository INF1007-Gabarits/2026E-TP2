# INF1007 — TP2 : SocialPoly 2026
# Exercice 03 : Publications et exceptions

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# Hiérarchie d'exceptions
# ---------------------------------------------------------------------------

class ErreurSocialPoly(Exception):
    """Classe de base pour toutes les erreurs de la plateforme SocialPoly."""
    pass


class ErreurContenuVide(ErreurSocialPoly):
    """Levée lorsqu'un contenu vide est fourni à une publication."""
    # TODO (un simple pass suffit si vous n'ajoutez pas de logique)
    pass


class ErreurPermissionRefusee(ErreurSocialPoly):
    """Levée lorsqu'une action non autorisée est tentée."""
    # TODO
    pass


# ---------------------------------------------------------------------------
# Classe abstraite
# ---------------------------------------------------------------------------

class Publication(ABC):
    """
    Classe abstraite représentant une publication sur SocialPoly.
    Ne peut pas être instanciée directement.
    """

    def __init__(self, auteur: str, contenu: str):
        """
        Initialise une Publication.

        Lève ErreurContenuVide("Le contenu ne peut pas etre vide.")
        si contenu est une chaîne vide.

        Args:
            auteur  : Pseudo de l'auteur.
            contenu : Texte de la publication (ne peut pas être vide).
        """
        # TODO
        pass

    @abstractmethod
    def afficher(self) -> str:
        """Retourne une représentation textuelle de la publication."""
        pass

    @abstractmethod
    def liker(self, pseudo: str) -> str:
        """Gère l'action 'j'aime' pour la publication."""
        pass


# ---------------------------------------------------------------------------
# Classes concrètes
# ---------------------------------------------------------------------------

class Post(Publication):
    """Représente un article publié sur SocialPoly."""

    def __init__(self, auteur: str, titre: str, contenu: str):
        """
        Initialise un Post.

        Appelle le constructeur parent (qui valide le contenu), puis initialise :
            - titre  : titre de l'article
            - _likes : liste des pseudos ayant aimé ce post, initialisée à []

        Args:
            auteur  : Pseudo de l'auteur.
            titre   : Titre de l'article.
            contenu : Texte de l'article (ne peut pas être vide).
        """
        # TODO
        pass

    def afficher(self) -> str:
        """
        Retourne la chaîne suivante (avec sauts de ligne) :

            [POST] AUTEUR : "TITRE"
            CONTENU
            Likes : N
        """
        # TODO
        pass

    def liker(self, pseudo: str) -> str:
        """
        Ajoute un like de pseudo à ce post.

        Lève ErreurPermissionRefusee("PSEUDO a deja aime ce post.")
        si pseudo a déjà aimé ce post.

        Sinon, ajoute pseudo à _likes et retourne :
            PSEUDO a aime le post "TITRE".
        """
        # TODO
        pass


class Commentaire(Publication):
    """Représente un commentaire en réponse à un post sur SocialPoly."""

    def __init__(self, auteur: str, titre_post: str, contenu: str):
        """
        Initialise un Commentaire.

        Appelle le constructeur parent (qui valide le contenu), puis initialise :
            - titre_post : titre du post auquel ce commentaire répond

        Args:
            auteur     : Pseudo de l'auteur.
            titre_post : Titre du post parent.
            contenu    : Texte du commentaire (ne peut pas être vide).
        """
        # TODO
        pass

    def afficher(self) -> str:
        """
        Retourne :
            [COMMENTAIRE] AUTEUR (en reponse a "TITRE_POST") : CONTENU
        """
        # TODO
        pass

    def liker(self, pseudo: str) -> str:
        """
        Les commentaires ne peuvent pas être aimés.
        Lève toujours ErreurPermissionRefusee("Les commentaires ne peuvent pas etre aimes.")
        """
        # TODO
        pass


if __name__ == "__main__":
    # Lire N (nombre de commandes)
    # Pour chaque commande, lire le mot-clé puis ses paramètres (un par ligne) :
    #
    #   POST         -> auteur, titre, contenu
    #   COMMENTAIRE  -> auteur, titre_post, contenu
    #   LIKER        -> pseudo, id (int)
    #   AFFICHER     -> id (int)
    #
    # Stocker les publications créées dans une liste (index = ordre de création réussie)
    # Si une ErreurSocialPoly est levée, afficher son message et passer à la commande suivante

    # TODO
    pass
