from datetime import date

from data import (medicines, stock, sales, LOW_STOCK_LIMIT,
                  NEAR_EXPIRY_DAYS, REPORT_FILE)
from utils import days_left

def medicine_wise_sales():
    result = {}
    for med_id, name, qty, amount, sale_date in sales:
        if name not in result:
            result[name] = [0, 0.0]
        result[name][0] += qty
        result[name][1] += amount
    return result

def category_wise_sales():
    result = {}
    for med_id, name, qty, amount, sale_date in sales:
        if med_id in medicines:
            category = medicines[med_id].category
        else:
            category = "Other"
        result[category] = result.get(category, 0) + amount
    return result

def low_stock_list():
    return [med_id for med_id, qty in stock.items() if qty < LOW_STOCK_LIMIT]

def near_expiry_list():
    result = []
    for med_id, med in medicines.items():
        if days_left(med.expiry_date) <= NEAR_EXPIRY_DAYS:
            result.append((med_id, med.expiry_date))
    return result

def build_report():
    lines = []
    lines.append("========== PHARMACY SUMMARY REPORT ==========")
    lines.append(f"Report date      : {date.today()}")
    lines.append(f"Total medicines  : {len(medicines)}")
    lines.append(f"Total sales      : {len(sales)}")
    total = sum(s[3] for s in sales)
    lines.append(f"Total revenue    : Rs.{total:.2f}")

    lines.append("\nBest-selling medicines (by quantity):")
    med_sales = medicine_wise_sales()
    ranking = sorted(med_sales.items(), key=lambda item: item[1][0], reverse=True)
    if len(ranking) == 0:
        lines.append("  No sales yet.")
    for rank, (name, (qty, amount)) in enumerate(ranking[:5], start=1):
        lines.append(f"  {rank}. {name:<15} Qty: {qty:<5} Amount: Rs.{amount:.2f}")

    lines.append(f"\nLow stock (below {LOW_STOCK_LIMIT} units):")
    low = low_stock_list()
    if len(low) == 0:
        lines.append("  None")
    for med_id in low:
        lines.append(f"  {med_id:<6}{medicines[med_id].name:<15}Qty: {stock[med_id]}")

    lines.append(f"\nNear expiry / expired (within {NEAR_EXPIRY_DAYS} days):")
    near = near_expiry_list()
    if len(near) == 0:
        lines.append("  None")
    for med_id, expiry in near:
        left = days_left(expiry)
        note = "EXPIRED" if left < 0 else f"{left} days left"
        lines.append(f"  {med_id:<6}{medicines[med_id].name:<15}{expiry}  ({note})")
    lines.append("=" * 45)
    return lines

def show_report():
    lines = build_report()
    print()
    print("\n".join(lines))
    choice = input("\nSave report to file? (y/n): ").strip().lower()
    if choice == "y":
        with open(REPORT_FILE, "w") as f:
            f.write("\n".join(lines) + "\n")
        print(f"Report saved to {REPORT_FILE}")

# Run this file alone to test Module 4: python3 module4_analysis.py
if __name__ == "__main__":
    from module3_file_manager import load_data
    print("===== Testing Module 4: Sales Analysis and Reports =====")
    load_data()
    show_report()
