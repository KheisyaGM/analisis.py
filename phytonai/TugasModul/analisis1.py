class Hero:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def info(self):
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}")


hero1 = Hero("Layla", 100, 15)

# Mengubah HP setelah objek dibuat
hero1.hp = 500

print("HP setelah diubah:", hero1.hp)
hero1.info()
