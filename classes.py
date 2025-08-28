
# ==================== ASSIGNMENT 1: SMARTPHONE CLASSES ====================
# Base class: Smartphone
class Smartphone:
    # Constructor to initialize each object with unique values
    def __init__(self, brand, model, storage, battery):
        self.brand = brand      # Brand of the smartphone
        self.model = model      # Model name
        self.storage = storage  # Storage in GB
        self.battery = battery  # Battery percentage

    # Method to display phone info
    def display_info(self):
        print(f"{self.brand} {self.model}")
        print(f"Storage: {self.storage}GB")
        print(f"Battery: {self.battery}%")

    # Method to simulate charging the phone
    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        print(f"Charged! Battery is now {self.battery}%")

# Inheritance: GamingPhone inherits from Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)  # Call parent constructor
        self.cooling_system = cooling_system  # Extra attribute

    # Overriding method
    def display_info(self):
        super().display_info()
        print(f"Cooling System: {self.cooling_system}")

    # Extra method
    def play_game(self, game):
        print(f"Playing {game} at high performance! ⚡")

# Objects
phone1 = Smartphone("Samsung", "Galaxy S21", 128, 75)
phone2 = GamingPhone("Asus", "ROG Phone 6", 256, 50, "Liquid Cooling")

phone1.display_info()
print()
phone2.display_info()
phone2.play_game("Genshin Impact")
