# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================
from abc import ABC, abstractmethod
class ComposantVentes(ABC):

    def __init__(self, nom: str):
        self._nom = nom

    @abstractmethod
    def ventes_totales():
        pass

    @abstractmethod
    def nombre_transactions():
        pass

    @abstractmethod
    def afficher():
        pass

class CompositeVentes(ComposantVentes, ABC):
    def __init__(self, nom, enfants: list):
        super().__init__(nom)
        self._enfants = enfants

    def ajouter(self, enfant: ComposantVentes):
        self._enfants.append(enfant)

    def retirer(self, enfant: ComposantVentes):
        self._enfants.remove(enfant)


# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================
# _ventes = []   # chaque vente : {"employe": str, "montant": float, "categorie": str}

class RegistreVentes():
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            nouvelle = super().__new__(cls)
            nouvelle._initialiser()
            cls._instance = nouvelle
        return cls._instance

    def _initialiser(self):
        self._ventes = []

    def enregistrer(self, employe_nom: str, montant: float, categorie: str) -> None:
        self._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})

    def total_par_categorie(self) -> dict:
        totaux = {}
        for v in self._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux

    def historique(self) -> list:
        return list(self._ventes)


# ============================================================
# Employe
# ============================================================

class Employe (ComposantVentes):
    def __init__(self, nom: str):
        super().__init__(nom)

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        total = 0.0
        for v in _ventes:
            if v["employe"] == self._nom:
                total += v["montant"]
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for v in _ventes:
            if v["employe"] == self._nom:
                count += 1
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Succursale
# ============================================================

class Succursale(CompositeVentes):
    def __init__(self, nom: str, enfants: list[ComposantVentes] = []):
        super().__init__(nom, enfants)

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        total = 0.0
        for e in self._enfants:
            total += e.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for e in self._enfants:
            count += e.nombre_transactions()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏬 Succursale : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._enfants:
            e.afficher(indent + 1)


# ============================================================
# Region
# ============================================================

class Region(CompositeVentes):
    def __init__(self, nom: str, enfants: list[ComposantVentes] = []):
        super().__init__(nom, enfants)

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        total = 0.0
        for s in self._enfants:
            total += s.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for s in self._enfants:
            count += s.nombre_transactions()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🗺️ Région : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for s in self._enfants:
            s.afficher(indent + 1)


# ============================================================
# Compagnie
# ============================================================

class Compagnie(CompositeVentes):
    def __init__(self, nom: str, enfants: list[ComposantVentes] = []):
        super().__init__(nom, enfants)

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        total = 0.0
        for r in self._enfants:
            total += r.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for r in self._enfants:
            count += r.nombre_transactions()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 Compagnie : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for r in self._enfants:
            r.afficher(indent + 1)


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Ventes
    enregistrer_vente("Alice", 59.99, "Jeux vidéo")
    enregistrer_vente("Alice", 24.50, "Cartes à collectionner")
    enregistrer_vente("Bob",   89.99, "Jeux vidéo")
    enregistrer_vente("Carol", 44.00, "Jeux de société")
    enregistrer_vente("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter_employe(alice)
    montreal.ajouter_employe(bob)

    laval = Succursale("Laval")
    laval.ajouter_employe(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter_succursale(montreal)
    quebec.ajouter_succursale(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter_region(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {total_par_categorie()}")
