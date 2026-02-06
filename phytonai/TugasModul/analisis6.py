class Hero:
    def __init__(self, nama):
        self.nama = nama

    def serang(self):
        print("Hero menyerang.")


class Mage(Hero):
    def serang(self):
        print(f"{self.nama} (Mage) melempar bola api!")


class Archer(Hero):
    def serang(self):
        print(f"{self.nama} (Archer) memanah musuh!")


class Fighter(Hero):
    def serang(self):
        print(f"{self.nama} (Fighter) menyerang dengan pedang!")


class Healer(Hero):
    def serang(self):
        print(f"{self.nama} tidak menyerang, tapi menyembuhkan teman!")


pasukan = [
    Mage("Eudora"),
    Archer("Miya"),
    Fighter("Zilong"),
    Healer("Rafaela")
]

print("--- PERANG DIMULAI ---")
for pahlawan in pasukan:
    pahlawan.serang()
