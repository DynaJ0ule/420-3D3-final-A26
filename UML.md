```mermaid
classDiagram

class ComposantVente{
    + *afficher*()
    + *ventes_totales*()
    + *nombres_transactions*()
}

class Compositevente{
    - _enfants: list
    + ajouter(e : ComposantVente)
    + retirer(e: ComposantVente)
}

class Employe{
    + aficher()
    + ventes_totales()
    + nombres_transactions()
}

class Succursale {
    + aficher()
    + ventes_totales()
    + nombres_transactions()
}

class Region {
    + aficher()
    + ventes_totales()
    + nombres_transactions()
}

class Compagnie {
    + aficher()
    + ventes_totales()
    + nombres_transactions()
}

class RegistreVentes{
    SINGLETON*
    - _ventes
    + enregistrer(employe_nom: str, montant: float, categorie: str)
    + total_par_categorie()
    + historique()
}
```