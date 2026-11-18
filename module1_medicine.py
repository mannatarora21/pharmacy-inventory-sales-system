from data import medicines, stock, categories
from utils import get_positive_int, get_date, InvalidQuantityError, InvalidDateError

class Medicine:
    med_type = "medicine"

    def __init__(self, med_id, name, category, price, expiry_date):
        self.med_id = med_id
        self.name = name
        self.category = category
        self.price = price
        self.expiry_date = expiry_date

    def calculate_storage_requirement(self):
        return "Store in a cool and dry place"

    def show(self):
        print(f"{self.med_id:<6}{self.name:<15}{self.category:<12}"
              f"Rs.{self.price:<8}{self.expiry_date}")

class Tablet(Medicine):
    med_type = "tablet"

    def calculate_storage_requirement(self):
        return "Room temperature, keep strips in box"

class Syrup(Medicine):
    med_type = "syrup"

    def calculate_storage_requirement(self):
        return "Keep bottle closed, away from sunlight"

class Injection(Medicine):
    med_type = "injection"

    def calculate_storage_requirement(self):
        return "Cold storage (2-8 degree C)"

MEDICINE_TYPES = {"tablet": Tablet, "syrup": Syrup, "injection": Injection}

def add_medicine():
    print("\n--- Add New Medicine ---")
    try:
        med_id = input("Enter Medicine ID: ").strip().upper()
        if med_id in medicines:
            print("Error: This Medicine ID already exists!")
            return
        med_type = input("Type (tablet / syrup / injection): ").strip().lower()
        if med_type not in MEDICINE_TYPES:
            print("Error: Invalid medicine type!")
            return

        name = input("Enter Name: ").strip().title()
        category = input("Category (e.g. Painkiller, Antibiotic): ").strip().title()
        if name == "" or category == "" or "," in name + category:
            print("Error: Name and category cannot be empty or contain commas!")
            return
        price = float(input("Enter Price: "))
        if price <= 0:
            raise ValueError("Price must be positive")
        expiry = get_date("Expiry Date (YYYY-MM-DD): ")
        qty = get_positive_int("Initial Quantity: ")

        med = MEDICINE_TYPES[med_type](med_id, name, category, price, expiry)
        medicines[med_id] = med
        stock[med_id] = qty
        categories.add(category)
        print(f"{name} added successfully!")

    except ValueError:
        print("Error: Price must be a valid positive number!")
    except (InvalidQuantityError, InvalidDateError) as e:
        print("Error:", e)

def view_medicines():
    print("\n--- All Medicines ---")
    if len(medicines) == 0:
        print("No medicines added yet.")
        return
    print(f"{'ID':<6}{'Name':<15}{'Category':<12}{'Price':<12}{'Expiry'}")
    print("-" * 55)
    for med_id in medicines:
        medicines[med_id].show()
    print("\nCategories:", ", ".join(sorted(categories)))

def view_storage():
    print("\n--- Storage Requirements ---")
    for med in medicines.values():
        print(f"{med.name:<15}: {med.calculate_storage_requirement()}")

def load_sample_data():
    sample = [
        Tablet("M1", "Paracetamol", "Painkiller", 20.0, "2027-05-10"),
        Syrup("M2", "Benadryl", "Cough", 95.0, "2026-12-01"),
        Injection("M3", "Insulin", "Diabetes", 350.0, "2026-11-15"),
    ]
    quantities = [50, 8, 15]
    for i in range(len(sample)):
        med = sample[i]
        medicines[med.med_id] = med
        stock[med.med_id] = quantities[i]
        categories.add(med.category)

# Run this file alone to test Module 1: python3 module1_medicine.py
if __name__ == "__main__":
    print("===== Testing Module 1: Medicine Management =====")
    load_sample_data()
    view_medicines()
    view_storage()
    add_medicine()
    view_medicines()
