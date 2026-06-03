# TP2 : Programmation orientée objet — SocialPoly 2026

:alarm_clock: Date de remise : **Le XX juillet 2026 à 23:59**

:mailbox_with_mail: **À remettre sur GitHub Classroom** (vous devez utiliser les commandes git vues au TP0)

## Introduction

Bienvenue dans le TP2 de INF1007 !

SocialPoly 2026 est une plateforme de réseau social conçue pour la communauté étudiante de Polytechnique Montréal. Elle permet aux étudiants de créer des profils, de publier du contenu académique et d'interagir au sein de communautés thématiques. Dans ce TP, vous implémenterez les composantes principales de cette plateforme en appliquant les principes de la **programmation orientée objet** vus au chapitre 11 : classes, héritage, polymorphisme, classes abstraites, exceptions personnalisées, méthodes de classe et méthodes statiques.

**Consignes générales :**
- Respectez **exactement** les formats de sortie demandés (majuscules/minuscules, orthographe, ponctuation, espaces, etc.)
- Aucune erreur Python non gérée ne doit apparaître lors de l'exécution
- Chaque exercice est **indépendant** : vous devez redéfinir les classes nécessaires dans chaque fichier, **sans importer d'autres fichiers du TP**
- Le niveau de difficulté est progressif

## Exercices

SocialPoly 2026 regroupe trois types de membres : des utilisateurs ordinaires, des créateurs de contenu académique, et des modérateurs de communautés. Ils peuvent publier des articles et des commentaires, interagir entre eux, et sont organisés au sein d'un réseau centralisé.

## 01. Classe de base — `Utilisateur`

### Contexte

Nous commençons par modéliser un membre de la plateforme. Un utilisateur possède un nom, un pseudo, un âge et une adresse courriel. Certains attributs doivent être validés lors de leur assignation.

### À implémenter

Définissez la classe `Utilisateur` avec les spécifications suivantes.

**Constructeur :**
```python
def __init__(self, nom: str, pseudo: str, age: int, courriel: str):
```

Il doit assigner `nom` et `pseudo` directement, puis utiliser les **setters** pour assigner `age` et `courriel`, c'est-à-dire écrire `self.age = age` (et non `self._age = age`) afin de déclencher les validations.

**Propriétés avec validation :**

`age` (getter + setter) :
- Stocké dans l'attribut privé `_age`
- Le setter valide que la valeur est un entier et qu'elle est supérieure ou égale à 13
- Si invalide, lever `ValueError("Erreur - age invalide.")`

`courriel` (getter + setter) :
- Stocké dans l'attribut privé `_courriel`
- Le setter valide que la chaîne contient **exactement un** caractère `@`, et que les parties avant et après le `@` sont non vides (exemples valides : `jean@polymtl.ca` ; exemples invalides : `jean`, `@`, `jean@`, `@polymtl.ca`, `a@@b`)
- Si invalide, lever `ValueError("Erreur - courriel invalide.")`

**Méthodes :**

`afficher_profil(self)` : Affiche les informations du profil (voir format ci-dessous). Cette méthode ne retourne rien, elle affiche directement avec `print`.

`est_adulte(self) -> bool` : Retourne `True` si l'âge est supérieur ou égal à 18, `False` sinon.

### Programme principal

Le programme lit 4 valeurs, **une par ligne** :
1. Nom complet (chaîne de caractères)
2. Pseudo (chaîne de caractères)
3. Âge (à convertir en entier)
4. Adresse courriel

**Validation :**

Utilisez des blocs `try/except` pour capturer les `ValueError` levées par les setters. L'âge doit être validé en premier (conversion en entier, puis assignation), puis le courriel. Dès qu'une erreur est rencontrée, afficher le message d'erreur exact et terminer le programme.

**Sortie en cas de succès :**

```text
=== Profil de PSEUDO ===
Nom : NOM
Age : AGE ans
Courriel : COURRIEL
Statut : Adulte
```

ou `Statut : Mineur` si `est_adulte()` retourne `False`.

**Exemples :**

Entrée :
```text
Jean Tremblay
jtremblay
21
jean@polymtl.ca
```

Sortie :
```text
=== Profil de jtremblay ===
Nom : Jean Tremblay
Age : 21 ans
Courriel : jean@polymtl.ca
Statut : Adulte
```

---

Entrée :
```text
Léa Côté
lc
douze
lea@polymtl.ca
```

Sortie :
```text
Erreur - age invalide.
```

---

Entrée :
```text
Marc Leblanc
mleblanc
16
marcleblanc
```

Sortie :
```text
Erreur - courriel invalide.
```

## 02. Héritage et polymorphisme — `Createur` et `Moderateur`

### Contexte

La plateforme distingue trois types de membres. Dans cet exercice, vous modélisez cette hiérarchie à l'aide de l'héritage.

### Classe de base fournie

Copiez la classe suivante dans votre fichier `exo2.py` :

```python
class Utilisateur:
    def __init__(self, nom: str, pseudo: str):
        self.nom = nom
        self.pseudo = pseudo

    def afficher_profil(self) -> str:
        return f"[Utilisateur] {self.pseudo} — {self.nom}"

    def __str__(self) -> str:
        return self.afficher_profil()
```

### À implémenter

#### Classe `Createur(Utilisateur)`

Un créateur de contenu publie des articles académiques sur la plateforme.

Attributs supplémentaires (initialisés dans le constructeur) :
- `specialite` (`str`) : domaine d'expertise du créateur
- `nb_publications` (`int`) : nombre de publications, initialisé à `0`

Constructeur :
```python
def __init__(self, nom: str, pseudo: str, specialite: str):
```

Méthodes :

`publier(self, titre: str) -> str` :
- Incrémente `nb_publications` de 1
- Retourne exactement : `[PSEUDO] a publie : "TITRE" (TOTAL publication(s))`

`afficher_profil(self) -> str` (redéfinition de la méthode parente) :
- Retourne exactement : `[Createur] PSEUDO — NOM | Specialite : SPECIALITE | Publications : NB_PUBLICATIONS`

#### Classe `Moderateur(Utilisateur)`

Un modérateur est responsable d'un secteur thématique de la plateforme.

Attributs supplémentaires :
- `secteur` (`str`) : secteur thématique géré
- `nb_moderations` (`int`) : nombre d'actions de modération, initialisé à `0`

Constructeur :
```python
def __init__(self, nom: str, pseudo: str, secteur: str):
```

Méthodes :

`moderer(self, pseudo_cible: str) -> str` :
- Incrémente `nb_moderations` de 1
- Retourne exactement : `[PSEUDO] a modere l'utilisateur PSEUDO_CIBLE (TOTAL moderation(s))`

`afficher_profil(self) -> str` (redéfinition) :
- Retourne exactement : `[Moderateur] PSEUDO — NOM | Secteur : SECTEUR | Moderations : NB_MODERATIONS`

### Programme principal

Le programme doit :
1. Lire un entier `N` : le nombre d'utilisateurs à créer
2. Pour chaque utilisateur, lire les données selon son type, dans le format suivant :

```text
TYPE
NOM
PSEUDO
[SPECIALITE]   (uniquement si TYPE == createur)
[SECTEUR]      (uniquement si TYPE == moderateur)
```

où `TYPE` est l'une des valeurs : `utilisateur`, `createur`, `moderateur`.

3. Pour chaque utilisateur créé, dans l'ordre de saisie :
   - Afficher le résultat de `afficher_profil()`
   - Si c'est un `Createur` : appeler `publier("Premier article")` et afficher le résultat retourné
   - Si c'est un `Moderateur` : appeler `moderer("admin")` et afficher le résultat retourné

**Exemple :**

Entrée :
```text
3
createur
Marie Dupont
mdupont
Mathematiques
moderateur
Pierre Martin
pmartin
Informatique
utilisateur
Sophie Bernard
sbernard
```

Sortie :
```text
[Createur] mdupont — Marie Dupont | Specialite : Mathematiques | Publications : 0
[mdupont] a publie : "Premier article" (1 publication(s))
[Moderateur] pmartin — Pierre Martin | Secteur : Informatique | Moderations : 0
[pmartin] a modere l'utilisateur admin (1 moderation(s))
[Utilisateur] sbernard — Sophie Bernard
```

## 03. Publications et exceptions

### Contexte

Les membres de SocialPoly peuvent publier des articles (`Post`) et des commentaires (`Commentaire`). Ces deux types partagent des comportements communs modélisés par une classe abstraite. Certaines opérations peuvent échouer : un contenu vide n'est pas accepté, et certaines actions sont limitées par les règles de la plateforme.

### À implémenter

#### Hiérarchie d'exceptions

Définissez les exceptions suivantes :

```
ErreurSocialPoly(Exception)
├── ErreurContenuVide(ErreurSocialPoly)
└── ErreurPermissionRefusee(ErreurSocialPoly)
```

#### Classe abstraite `Publication`

La classe `Publication` hérite de `ABC` (module `abc`) et ne peut pas être instanciée directement.

Attributs (initialisés dans `__init__`) :
- `auteur` (`str`) : pseudo de l'auteur
- `contenu` (`str`) : texte de la publication

Le constructeur doit vérifier que `contenu` n'est pas une chaîne vide (`""`). Si c'est le cas, lever :
```python
ErreurContenuVide("Le contenu ne peut pas etre vide.")
```

Méthodes abstraites (décorées avec `@abstractmethod`) :
- `afficher(self) -> str`
- `liker(self, pseudo: str) -> str`

#### Classe `Post(Publication)`

Un post est un article publié par un créateur.

Attributs supplémentaires :
- `titre` (`str`) : titre de l'article
- `_likes` (`list`) : liste des pseudos ayant aimé ce post, initialisée à `[]`

Constructeur :
```python
def __init__(self, auteur: str, titre: str, contenu: str):
```

`afficher(self) -> str` :
Retourne la chaîne suivante (attention aux sauts de ligne) :
```text
[POST] AUTEUR : "TITRE"
CONTENU
Likes : N
```

`liker(self, pseudo: str) -> str` :
- Si `pseudo` est déjà dans `_likes`, lever `ErreurPermissionRefusee("PSEUDO a deja aime ce post.")`
- Sinon, ajouter `pseudo` à `_likes` et retourner : `PSEUDO a aime le post "TITRE".`

#### Classe `Commentaire(Publication)`

Un commentaire est une réponse à un post existant.

Attributs supplémentaires :
- `titre_post` (`str`) : titre du post auquel ce commentaire répond

Constructeur :
```python
def __init__(self, auteur: str, titre_post: str, contenu: str):
```

`afficher(self) -> str` :
Retourne :
```text
[COMMENTAIRE] AUTEUR (en reponse a "TITRE_POST") : CONTENU
```

`liker(self, pseudo: str) -> str` :
- Les commentaires ne peuvent pas être aimés
- Lever `ErreurPermissionRefusee("Les commentaires ne peuvent pas etre aimes.")`

### Programme principal

Le programme lit une suite de commandes. Chaque commande est identifiée par un mot-clé sur sa propre ligne, suivi de ses paramètres, un par ligne.

Format d'entrée global :
```text
N
COMMANDE_1
[paramètres]
COMMANDE_2
[paramètres]
...
```

où `N` est le nombre total de commandes.

**Commandes disponibles :**

`POST` — crée un `Post` et l'ajoute à une liste de publications (3 paramètres) :
```text
POST
AUTEUR
TITRE
CONTENU
```

`COMMENTAIRE` — crée un `Commentaire` et l'ajoute à la liste (3 paramètres) :
```text
COMMENTAIRE
AUTEUR
TITRE_POST
CONTENU
```

`LIKER` — appelle `liker()` sur la publication à l'index `ID` (2 paramètres) :
```text
LIKER
PSEUDO
ID
```

`AFFICHER` — appelle `afficher()` sur la publication à l'index `ID` et affiche le résultat (1 paramètre) :
```text
AFFICHER
ID
```

Les publications sont stockées dans une liste et numérotées à partir de 0, dans l'ordre de leur création réussie. Si la création échoue (ex. contenu vide), la publication n'est **pas** ajoutée à la liste.

Si une exception `ErreurSocialPoly` est levée lors de l'exécution d'une commande, afficher son message et passer à la commande suivante.

**Exemple :**

Entrée :
```text
6
POST
mdupont
Introduction a Python
Voici un article sur Python.
POST
sbernard
Structures de donnees

COMMENTAIRE
sbernard
Introduction a Python
Super article, merci !
LIKER
pmartin
0
LIKER
pmartin
0
AFFICHER
0
```

Sortie :
```text
Le contenu ne peut pas etre vide.
pmartin a aime le post "Introduction a Python".
pmartin a deja aime ce post.
[POST] mdupont : "Introduction a Python"
Voici un article sur Python.
Likes : 1
```

Notes :
- La commande `POST sbernard Structures de donnees` avec un contenu vide lève `ErreurContenuVide`. Son message est affiché, et cette publication n'est pas ajoutée à la liste.
- La liste contient donc : `publications[0]` = le post de `mdupont`, `publications[1]` = le commentaire de `sbernard`.
- La deuxième tentative de like par `pmartin` lève `ErreurPermissionRefusee`, dont le message est affiché.

## 04. Réseau et méthodes de classe

### Contexte

Dans ce dernier exercice, vous implémenterez une classe `Reseau` qui gère les membres de la plateforme, ainsi qu'une version enrichie de `Utilisateur` avec une méthode de classe (`@classmethod`) permettant de créer des utilisateurs à partir de données CSV. Vous utiliserez également des méthodes statiques (`@staticmethod`) pour valider les données.

### À implémenter

#### Classe `Utilisateur`

Définissez la classe `Utilisateur` suivante (version simplifiée sans validation dans les setters) :

| Attribut | Type | Description |
|----------|------|-------------|
| `nom` | `str` | Nom complet |
| `pseudo` | `str` | Identifiant |
| `age` | `int` | Âge |
| `courriel` | `str` | Adresse courriel |

Constructeur :
```python
def __init__(self, nom: str, pseudo: str, age: int, courriel: str):
```

`__str__(self) -> str` : Retourne exactement `PSEUDO (NOM, AGE ans)`

`depuis_csv(cls, ligne: str)` — **méthode de classe** :
- Reçoit une chaîne au format `"nom,pseudo,age,courriel"` (4 champs séparés par des virgules)
- Crée et retourne une instance de `Utilisateur` en parsant cette chaîne
- L'âge doit être converti en entier

#### Classe `Reseau`

La classe `Reseau` gère un ensemble d'utilisateurs.

**Variable de classe :**
- `_nb_reseaux` (`int`) : compte le nombre total d'instances de `Reseau` créées depuis le début du programme, initialisé à `0`

**Constructeur :**
```python
def __init__(self, nom: str):
```
- Initialise `self.nom` et un dictionnaire vide `self._utilisateurs` (clé : pseudo, valeur : objet `Utilisateur`)
- Incrémente `Reseau._nb_reseaux` de 1

**Méthodes statiques :**

`valider_pseudo(pseudo: str) -> bool` :
- Retourne `True` si le pseudo contient uniquement des lettres, des chiffres ou des underscores (`_`), et a une longueur entre 3 et 20 caractères inclus
- Retourne `False` sinon

`valider_courriel(courriel: str) -> bool` :
- Retourne `True` si la chaîne contient exactement un `@`, avec des parties non vides avant et après
- Retourne `False` sinon

**Méthodes d'instance :**

`ajouter(self, utilisateur: Utilisateur) -> str` :
- Si `valider_pseudo(utilisateur.pseudo)` est `False` : retourne `"Erreur - pseudo invalide."`
- Si `valider_courriel(utilisateur.courriel)` est `False` : retourne `"Erreur - courriel invalide."`
- Si le pseudo existe déjà dans le réseau : retourne `"Erreur - pseudo deja utilise."`
- Sinon : ajoute l'utilisateur au dictionnaire et retourne `"PSEUDO ajoute au reseau."`

`trouver(self, pseudo: str)` :
- Retourne l'objet `Utilisateur` dont le pseudo correspond, ou `None` si introuvable

`afficher_stats(self)` : Affiche les statistiques du réseau selon le format suivant :
```text
=== Stats du reseau NOM_RESEAU ===
Nombre d'utilisateurs : N
Reseaux crees : R
```
où `N` est le nombre d'utilisateurs dans ce réseau et `R` est la valeur de `Reseau._nb_reseaux`.

### Programme principal

Le programme lit les données dans le format suivant :

```text
NOM_RESEAU
N_UTILISATEURS
ligne_csv_1
ligne_csv_2
...
N_REQUETES
pseudo_1
pseudo_2
...
```

Pour chaque ligne CSV, créer un `Utilisateur` avec `Utilisateur.depuis_csv()`, puis appeler `reseau.ajouter()` et afficher le message retourné.

Après la saisie des utilisateurs, afficher `---`.

Pour chaque requête (pseudo à rechercher), appeler `reseau.trouver()` et afficher :
- `PSEUDO : STR_UTILISATEUR` si trouvé (où `STR_UTILISATEUR` est le résultat de `str(utilisateur)`)
- `PSEUDO : Utilisateur introuvable.` si non trouvé

Après les requêtes, afficher `---`, puis appeler `reseau.afficher_stats()`.

**Exemple :**

Entrée :
```text
SocialPoly
4
Jean Tremblay,jtremblay,21,jean@polymtl.ca
Marie Dupont,mdupont,28,marie@polymtl.ca
Pierre Martin,pmartin,25,pierre@polymtl.ca
Marie Dupont,mdupont,30,marie2@polymtl.ca
2
jtremblay
inconnu
```

Sortie :
```text
jtremblay ajoute au reseau.
mdupont ajoute au reseau.
pmartin ajoute au reseau.
Erreur - pseudo deja utilise.
---
jtremblay : jtremblay (Jean Tremblay, 21 ans)
inconnu : Utilisateur introuvable.
---
=== Stats du reseau SocialPoly ===
Nombre d'utilisateurs : 3
Reseaux crees : 1
```

## Fichiers du projet

- `README.md` : consignes et informations générales
- `exo1.py` : exercice 01
- `exo2.py` : exercice 02
- `exo3.py` : exercice 03
- `exo4.py` : exercice 04

**Vous devez compléter les exercices à l'intérieur des fichiers `exo1.py` à `exo4.py`.**

## Directives pour la remise

Vous devez remettre votre travail avant 23:59 le XX juillet 2026.

Votre travail doit être remis en utilisant les commandes git vues au TP0, sur votre répertoire GitHub créé avec GitHub Classroom. Nous corrigerons votre dernier commit avant la date limite.

## Barème de correction

| Exercice | Critère | Description | Points |
|----------|---------|-------------|--------|
| **Exercice 1 — Classe de base** | | | **/4.0** |
| 1.1 | Constructeur | Déclaration correcte, assignation via les setters | 0.5 |
| 1.2 | @property age | Getter, setter et validation (>= 13, entier) | 1.0 |
| 1.3 | @property courriel | Getter, setter et validation (format @) | 1.0 |
| 1.4 | est_adulte() | Retourne le bon booléen | 0.5 |
| 1.5 | afficher_profil() + main | Format exact, gestion des erreurs avec try/except | 1.0 |
| **Exercice 2 — Héritage et polymorphisme** | | | **/5.0** |
| 2.1 | Classe Createur | Héritage, attributs supplémentaires, constructeur | 0.75 |
| 2.2 | Createur.publier() | Incrémentation et format de sortie exact | 0.75 |
| 2.3 | Createur.afficher_profil() | Redéfinition correcte et format exact | 0.5 |
| 2.4 | Classe Moderateur | Héritage, attributs supplémentaires, constructeur | 0.75 |
| 2.5 | Moderateur.moderer() | Incrémentation et format de sortie exact | 0.75 |
| 2.6 | Moderateur.afficher_profil() | Redéfinition correcte et format exact | 0.5 |
| 2.7 | Polymorphisme dans le main | Appels polymorphes avec isinstance, sortie correcte | 1.0 |
| **Exercice 3 — Classes abstraites et exceptions** | | | **/6.0** |
| 3.1 | Hiérarchie d'exceptions | ErreurSocialPoly, ErreurContenuVide, ErreurPermissionRefusee | 1.0 |
| 3.2 | Classe abstraite Publication | ABC, @abstractmethod, validation contenu vide | 1.0 |
| 3.3 | Classe Post | afficher() et liker() corrects (format, gestion doublons) | 1.5 |
| 3.4 | Classe Commentaire | afficher() et liker() corrects (refus du like) | 1.0 |
| 3.5 | Programme principal | Lecture des commandes, gestion des exceptions, sortie exacte | 1.5 |
| **Exercice 4 — Méthodes de classe et statiques** | | | **/5.0** |
| 4.1 | Utilisateur.depuis_csv() | @classmethod, parsing correct de la chaîne CSV | 0.75 |
| 4.2 | Reseau._nb_reseaux | Variable de classe incrémentée à chaque instanciation | 0.5 |
| 4.3 | Reseau.valider_pseudo() | @staticmethod, règles longueur et caractères | 0.75 |
| 4.4 | Reseau.valider_courriel() | @staticmethod, règles format @ | 0.75 |
| 4.5 | Reseau.ajouter() | Validation complète et gestion des doublons | 0.75 |
| 4.6 | Reseau.trouver() + afficher_stats() | Recherche correcte, format des stats | 0.5 |
| 4.7 | Programme principal | Lecture CSV, requêtes, affichage complet et exact | 1.0 |
| **Total** | | | **/20** |
