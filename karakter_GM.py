import random


class GMKarakter:
    def __init__(self, kaszt):
        self.nev = random.choice(["Elmenster", "Gandolf", "Thurinn", "Thorfin", "Elara", "Hylde", "Andarath", "Ikora", "Hayden", "Aldebaran"])
        self.faj = random.choice(["Ember", "Tünde", "Törp"])
        self.kaszt = kaszt
        self.ero = random.randint(1, 10)
        self.ugyesseg = random.randint(1, 10)
        self.intelligencia = random.randint(1, 10)
        self.eletero = 50 + self.ero * 5
        kepessegek = {
            "Harcos": ["Pajzsroham", "Erős csapás", "Hárítás", "Csatakiáltás"],
            "Mágus": ["Tűzgolyó", "Gyógyítás", "Jégpajzs", "Villámcsapás"],
            "Vadász": ["Íjászat", "Lopakodás", "Nyomkövetés", "Csapdaállítás"],
        }
        self.kepessegek = random.sample(kepessegek[kaszt], 2)


def gm_generalas(kaszt="Véletlen"):
    if kaszt == "Véletlen":
        kaszt = random.choice(["Harcos", "Mágus", "Vadász"])
    return GMKarakter(kaszt)
