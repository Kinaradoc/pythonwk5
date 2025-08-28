# Parent Class
class Superhero:
    def __init__(self, name, power, universe):
        self.name = name
        self.power = power
        self.universe = universe

    def introduce(self):
        print(f"I'm {self.name} from {self.universe}, and I can {self.power}!")

    def fight_crime(self):
        print(f"{self.name} is fighting crime using {self.power}!")

# Child Class using Inheritance
class TechHero(Superhero):
    def __init__(self, name, power, universe, gadgets):
        super().__init__(name, power, universe)
        self.gadgets = gadgets

    def use_gadget(self):
        print(f"{self.name} uses gadgets: {', '.join(self.gadgets)}")

# Example usage
hero1 = Superhero("StormFlash", "control lightning", "MegaVerse")
hero1.introduce()
hero1.fight_crime()

print()  # for spacing

hero2 = TechHero("GearMan", "super intelligence", "TechWorld", ["Grapple Gun", "Nano Suit"])
hero2.introduce()
hero2.use_gadget()
