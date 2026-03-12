from abc import ABC, abstractmethod
from dataclasses import dataclass


class Boisson(ABC):

    @abstractmethod
    def cout(self):
        pass

    @abstractmethod
    def description(self):
        pass

    def afficher_commande(self):
        print(f"Commande : {self.description()}")
        print(f"Prix : {self.cout():.1f}€")

    def __add__(self, other):
        return BoissonCombinee(self, other)


class Cafe(Boisson):

    def cout(self):
        return 2.0

    def description(self):
        return "Café simple"


class The(Boisson):

    def cout(self):
        return 1.5

    def description(self):
        return "Thé"


class DecorateurBoisson(Boisson):

    def __init__(self, boisson):
        self._boisson = boisson


class Lait(DecorateurBoisson):

    def cout(self):
        return self._boisson.cout() + 0.5

    def description(self):
        return self._boisson.description() + ", Lait"


class Sucre(DecorateurBoisson):

    def cout(self):
        return self._boisson.cout() + 0.2

    def description(self):
        return self._boisson.description() + ", Sucre"


class BoissonCombinee(Boisson):

    def __init__(self, b1, b2):
        self._b1 = b1
        self._b2 = b2

    def cout(self):
        return self._b1.cout() + self._b2.cout()

    def description(self):
        return self._b1.description() + " + " + self._b2.description()


@dataclass
class Client:
    nom: str
    numero: int
    points_fidelite: int = 0


class Caramel(DecorateurBoisson):

    def cout(self):
        return self._boisson.cout() + 0.7

    def description(self):
        return self._boisson.description() + ", Caramel"


class Commande:

    def __init__(self, client):
        self.client = client
        self.boissons = []

    def ajouter(self, boisson):
        self.boissons.append(boisson)

    def total(self):
        return sum(b.cout() for b in self.boissons)

    def afficher(self):
        print(f"Client     : {self.client.nom} (n°{self.client.numero})")
        print("Boissons   :")
        for b in self.boissons:
            print(f"  - {b.description()} : {b.cout():.2f}€")
        print(f"Total      : {self.total():.2f}€")


class CommandeSurPlace(Commande):

    def afficher(self):
        print("--- [COMMANDE SUR PLACE] ---")
        super().afficher()


class CommandeEmporter(Commande):

    def afficher(self):
        print("--- [COMMANDE À EMPORTER] ---")
        super().afficher()


class Fidelite:

    def ajouter_points(self, client, montant):
        points_gagnes = int(montant)
        client.points_fidelite += points_gagnes
        print(f"  +{points_gagnes} point(s) de fidélité ajouté(s).")
        print(f"  Total points de {client.nom} : {client.points_fidelite} pts")


class CommandeFidele(Commande, Fidelite):

    def valider(self):
        self.afficher()
        print("Fidélité   :")
        self.ajouter_points(self.client, self.total())


boisson = Cafe()
boisson = Lait(boisson)
boisson = Sucre(boisson)
boisson.afficher_commande()

print()

boisson2 = The()
boisson2 = Caramel(boisson2)
boisson2.afficher_commande()

print()

cafe = Cafe()
the = The()
menu = cafe + the
print(f"Description : {menu.description()}")
print(f"Prix total  : {menu.cout():.2f}€")

print()

client1 = Client(nom="Manar", numero=1)
b1 = Lait(Cafe())
b2 = Sucre(Caramel(The()))
commande1 = CommandeSurPlace(client1)
commande1.ajouter(b1)
commande1.ajouter(b2)
commande1.afficher()

print()

client2 = Client(nom="Nizar", numero=2)
b3 = Cafe()
b4 = Lait(Sucre(Cafe()))
commande2 = CommandeEmporter(client2)
commande2.ajouter(b3)
commande2.ajouter(b4)
commande2.afficher()

print()

client3 = Client(nom="Doha", numero=3)
b5 = Caramel(Lait(Cafe()))
b6 = The()
commande3 = CommandeFidele(client3)
commande3.ajouter(b5)
commande3.ajouter(b6)
commande3.valider()

print()
print(f"  Représentation client : {client3}")

print()

client4 = Client(nom="Abdelmoula", numero=4)
b7 = Sucre(Lait(Cafe()))
b8 = Caramel(The())
commande4 = CommandeFidele(client4)
commande4.ajouter(b7)
commande4.ajouter(b8)
commande4.valider()

print()
print(f"  Représentation client : {client4}")
