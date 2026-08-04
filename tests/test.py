class Telephone:
    def __init__(self, id_, marque, modele, prix, stock=1):
        self.id = id_
        self.marque = marque
        self.modele = modele
        self.prix = prix
        self.stock = stock

    def est_disponible(self) -> bool:
        return self.stock > 0

    def __str__(self):
        etat = "disponible" if self.est_disponible() else "rupture"
        return f"[{self.id}] {self.marque} {self.modele} — {self.prix} FCFA ({etat})"


class Marketplace:
    def __init__(self):
        self.telephones = {}   
        self._next_id = 1

    #ajouter un produit
    def ajouter(self, marque, modele, prix, stock=1):
        tel = Telephone(self._next_id, marque, modele, prix, stock)
        self.telephones[tel.id] = tel
        self._next_id += 1
        return tel
    
    #supprimer un produit
    def supprimer(self, id_):
        return self.telephones.pop(id_, None) is not None
    
    #modifier un produit
    def modifier_prix(self, id_, nouveau_prix):
        if id_ in self.telephones:
            self.telephones[id_].prix = nouveau_prix
            return True
        return False
    
    #lister les produits
    def lister(self):
        return list(self.telephones.values())
    
    #rechercher un produit
    def rechercher(self, mot_cle):
        mot_cle = mot_cle.lower()
        return [t for t in self.telephones.values()
                if mot_cle in t.marque.lower() or mot_cle in t.modele.lower()]

# le menu qui permetra de lister, ajouter et rechercher un produit
def menu():
    marche = Marketplace()
    marche.ajouter("Samsung", "Galaxy A15", 95000, 3)
    marche.ajouter("Apple", "iPhone 12", 280000, 1)

    while True:
        print("\n--- PhoneMarket ---")
        print("1. Lister les téléphones")
        print("2. Ajouter un téléphone")
        print("3. Rechercher")
        print("4. Quitter")
        choix = input("Choix : ")

        if choix == "1":
            for t in marche.lister():
                print(t)
        elif choix == "2":
            marque = input("Entrer la Marque : ")
            modele = input("Entrer le Modèle : ")
            prix = float(input("Entrer le Prix : "))
            marche.ajouter(marque, modele, prix)
        elif choix == "3":
            mot = input("Mot-clé : ")
            for t in marche.rechercher(mot):
                print(t)
        elif choix == "4":
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    menu()