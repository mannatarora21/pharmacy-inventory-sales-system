import matplotlib.pyplot as plt

from data import sales
from module4_analysis import medicine_wise_sales, category_wise_sales

def make_charts():
    if len(sales) == 0:
        print("No sales data to plot yet.")
        return
    med_sales = medicine_wise_sales()
    names = list(med_sales.keys())
    qtys = [med_sales[n][0] for n in names]

    plt.figure(figsize=(7, 4))
    plt.bar(names, qtys, color="steelblue")
    plt.title("Medicine-wise Sales (Quantity Sold)")
    plt.xlabel("Medicine")
    plt.ylabel("Units sold")
    plt.tight_layout()
    plt.savefig("medicine_sales.png")
    plt.close()

    cat_sales = category_wise_sales()
    plt.figure(figsize=(6, 6))
    plt.pie(list(cat_sales.values()), labels=list(cat_sales.keys()),
            autopct="%1.1f%%", startangle=90)
    plt.title("Category-wise Sales (Revenue Share)")
    plt.tight_layout()
    plt.savefig("category_sales.png")
    plt.close()
    print("Charts saved: medicine_sales.png, category_sales.png")

# Run this file alone to test Module 5: python3 module5_visualization.py
if __name__ == "__main__":
    from module3_file_manager import load_data
    print("===== Testing Module 5: Visualization =====")
    load_data()
    make_charts()
