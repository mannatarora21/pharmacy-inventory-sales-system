from datetime import datetime

from data import medicines, stock, sales, categories, INVENTORY_FILE, SALES_FILE
from module1_medicine import MEDICINE_TYPES, load_sample_data

def save_data():
    with open(INVENTORY_FILE, "w") as f:
        for med_id, med in medicines.items():
            f.write(f"{med_id},{med.med_type},{med.name},{med.category},"
                    f"{med.price},{med.expiry_date},{stock[med_id]}\n")
    with open(SALES_FILE, "w") as f:
        for s in sales:
            f.write(f"{s[0]},{s[1]},{s[2]},{s[3]},{s[4]}\n")

def load_data():
    try:
        with open(INVENTORY_FILE, "r") as f:
            for line_no, line in enumerate(f, start=1):
                line = line.strip()
                if line == "":
                    continue
                try:
                    med_id, med_type, name, category, price, expiry, qty = line.split(",")
                    datetime.strptime(expiry, "%Y-%m-%d")
                    med = MEDICINE_TYPES[med_type](med_id, name, category,
                                                   float(price), expiry)
                    medicines[med_id] = med
                    stock[med_id] = int(qty)
                    categories.add(category)
                except (ValueError, KeyError):
                    print(f"Warning: skipped bad line {line_no} in {INVENTORY_FILE}")
    except FileNotFoundError:
        print(f"{INVENTORY_FILE} not found. Starting with sample data.")
        load_sample_data()
        save_data()

    try:
        with open(SALES_FILE, "r") as f:
            for line_no, line in enumerate(f, start=1):
                line = line.strip()
                if line == "":
                    continue
                try:
                    med_id, name, qty, amount, sale_date = line.split(",")
                    sales.append((med_id, name, int(qty), float(amount), sale_date))
                except ValueError:
                    print(f"Warning: skipped bad line {line_no} in {SALES_FILE}")
    except FileNotFoundError:
        open(SALES_FILE, "w").close()

# Run this file alone to test Module 3: python3 module3_file_manager.py
if __name__ == "__main__":
    print("===== Testing Module 3: File Management =====")
    load_data()
    print(f"Loaded {len(medicines)} medicines and {len(sales)} sales from files.")
    save_data()
    print(f"Data saved to {INVENTORY_FILE} and {SALES_FILE}.")
