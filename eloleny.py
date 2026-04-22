class Eloleny:
    def __init__(self, nev, eletkor):
        self.nev = nev
        self.eletkor = eletkor

class Noveny(Eloleny):
    def __init__(self, nev, eletkor, vizigeny):
        super().__init__(nev, eletkor)
        self.vizigeny = vizigeny

class Allat(Eloleny):
    def __init__(self, nev, eletkor, labak_szama):
        super().__init__(nev, eletkor)
        self.labak_szama = labak_szama

class Gomba(Eloleny):
    def __init__(self, nev, eletkor, mergezo_e):
        super().__init__(nev, eletkor)
        self.mergezo_e = mergezo_e

n1 = Noveny("virag", 1, "sok")
a1 = Allat("kutya", 7, 4)
g1 = Gomba("Galoca", 1, True)

print(n1.nev, n1.eletkor, n1.vizigeny)
print(a1.nev, a1.eletkor, a1.labak_szama)
print(g1.nev, g1.eletkor, g1.mergezo_e)


class Konyv:
    def __init__(self, cim, szerzo):
        self.cim = cim
        self.szerzo = szerzo

    def __str__(self):
        return f"{self.cim} - {self.szerzo}"

class Konyvtar:
    def __init__(self):
        self.konyvek = []

    def hozzaad(self, cim, szerzo):
        self.konyvek.append((cim, szerzo))

    def __str__(self):
        szoveg = ""
        for cim, szerzo in self.konyvek:
            szoveg = szoveg + cim + " - " + szerzo + "\n"
        return szoveg

    def __add__(self, masik):
        uj = Konyvtar()
        uj.konyvek = self.konyvek + masik.konyvek
        return uj


konyvtar1 = Konyvtar()
konyvtar1.hozzaad("Egri csillagok", "Gárdonyi Géza")
konyvtar1.hozzaad("1984", "George Orwell")

konyvtar2 = Konyvtar()
konyvtar2.hozzaad("A kis herceg", "Antoine de Saint-Exupéry")
konyvtar2.hozzaad("Dűne", "Frank Herbert")

uj_konyvtar = konyvtar1 + konyvtar2
print(uj_konyvtar)