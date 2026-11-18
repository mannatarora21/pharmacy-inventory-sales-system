from data import medicines, stock, sales, LOW_STOCK_LIMIT
from utils import (get_positive_int, get_date, days_left,
                   InvalidQuantityError, InsufficientStockError, InvalidDateError)

def purchase():
    print("\n--- Purchase (Add Stock) ---")
    med_id = input("Enter Medicine ID: ").strip().upper()
    try:
        if med_id not in medicines:
            raise KeyError
        qty = get_positive_int("Enter quantity purchased: ")
        stock[med_id] = stock[med_id] + qty
        print(f"Stock updated. New stock of {medicines[med_id].name}: {stock[med_id]}")
    except KeyError:
        print("Error: Medicine ID not found!")
    except InvalidQuantityError as e:
        print("Error:", e)

def sell():
    print("\n--- Sell Medicine ---")
    med_id = input("Enter Medicine ID: ").strip().upper()
    try:
        if med_id not in medicines:
            raise KeyError
        med = medicines[med_id]
        if days_left(med.expiry_date) < 0:
            print("Error: This medicine has expired and cannot be sold!")
            return
        qty = get_positive_int("Enter quantity to sell: ")
        if qty > stock[med_id]:
            raise InsufficientStockError(
                f"Only {stock[med_id]} units available!")
        sale_date = get_date("Enter sale date (YYYY-MM-DD): ")

        stock[med_id] = stock[med_id] - qty
        amount = qty * med.price
        sale_record = (med_id, med.name, qty, amount, sale_date)
        sales.append(sale_record)

        print("\n------ BILL ------")
        print(f"Medicine : {med.name}")
        print(f"Quantity : {qty}")
        print(f"Price    : Rs.{med.price}")
        print(f"Total    : Rs.{amount:.2f}")
        print("------------------")

    except KeyError:
        print("Error: Medicine ID not found!")
    except (InvalidQuantityError, InvalidDateError) as e:
        print("Error:", e)
    except InsufficientStockError as e:
        print("Error:", e)
    finally:
        print("Sale operation finished.")

def view_stock():
    print("\n--- Current Stock ---")
    if len(stock) == 0:
        print("No stock available.")
        return
    print(f"{'ID':<6}{'Name':<15}{'Quantity':<10}{'Status'}")
    print("-" * 40)
    for med_id, qty in stock.items():
        if qty < LOW_STOCK_LIMIT:
            status = "LOW STOCK"
        else:
            status = "OK"
        print(f"{med_id:<6}{medicines[med_id].name:<15}{qty:<10}{status}")

def view_sales():
    print("\n--- Sales History ---")
    if len(sales) == 0:
        print("No sales yet.")
        return
    total = 0
    for s in sales:
        print(f"{s[4]}  {s[1]:<15} Qty: {s[2]:<5} Amount: Rs.{s[3]:.2f}")
        total = total + s[3]
    print(f"\nTotal Revenue: Rs.{total:.2f}")

# Run this file alone to test Module 2: python3 module2_inventory_sales.py
if __name__ == "__main__":
    from module1_medicine import load_sample_data
    print("===== Testing Module 2: Inventory and Sales =====")
    load_sample_data()
    view_stock()
    purchase()
    sell()
    view_stock()
    view_sales()
