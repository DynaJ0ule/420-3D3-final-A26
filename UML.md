```mermaid
classDiagram

class ComposantVentes{
    + _nom : str
    + *afficher*()
    + *ventes_totales*()
    + *nombres_transactions*()
}

class CompositeVentes{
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
    - _instance
    + enregistrer(employe_nom: str, montant: float, categorie: str)
    + total_par_categorie()
    + total_par_employe(nom_employe)
    + transactions_par_employe(nom_employe)
    + historique()
}

CompositeVentes --> ComposantVentes
CompositeVentes --o ComposantVentes
Employe --> ComposantVentes
Succursale --> CompositeVentes
Region --> CompositeVentes
Compagnie --> CompositeVentes
```