class auto:
    def __init__(self, spz, znacka, spotreba, kapacita, palivo, najeto):
        self.spz = spz
        self.znacka = znacka
        self.spotreba = spotreba
        self.kapacita = kapacita
        self.palivo = palivo
        self.najeto = najeto

    def nataknuj(self, litry):
        self.palivo += litry
        if (self.palivo + litry) > self.kapacita:
            return "nejde natankovat pres kapacitu"
        self.palivo += litry

    def dojezd(self):
        return 100 * self.palivo / self.spotreba

    def jed(self, km):
        if km > self.dojezd():
            raise ValueError("nelze ujet vic nez je v nadrzi")
        self.najeto += km
        self.palivo -= km * self.spotreba / 100


    def __str__(self):
        return f"Auto {self.znacka} s spz {self.spz} o spotrebe {self.spotreba} l/100km s nadrzi na {self.kapacita} l v nadrzi {self.palivo} a najeto {self.najeto}"


class garage:
    def __init__(self, nazev, auta):
        self.nazev = nazev
        self._auta = []

    def pridej(self, auto):
        self._auta.append(auto)

    def najdi(self, spz):
        pass

    def celkem_najeto(self):
        pass

    def potrebuji_natankovat():
        pass


if __name__ == "__main__":
    test = auto("6C38589", "Toyota", 5, 30, 0, 270000)
    print(test.dojezd())