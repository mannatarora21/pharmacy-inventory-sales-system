from module1_medicine import add_medicine, view_medicines, view_storage
from module2_inventory_sales import purchase, sell, view_stock, view_sales
from module3_file_manager import load_data, save_data
from module4_analysis import show_report
from module5_visualization import make_charts

def main():
    load_data()
    while True:
        print("\n========== PHARMACY MENU ==========")
        print("1. Add Medicine")
        print("2. View All Medicines")
        print("3. View Storage Requirements")
        print("4. Purchase (Add Stock)")
        print("5. Sell Medicine")
        print("6. View Stock")
        print("7. View Sales")
        print("8. Summary Report")
        print("9. Generate Charts")
        print("10. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_medicine()
            save_data()
        elif choice == "2":
            view_medicines()
        elif choice == "3":
            view_storage()
        elif choice == "4":
            purchase()
            save_data()
        elif choice == "5":
            sell()
            save_data()
        elif choice == "6":
            view_stock()
        elif choice == "7":
            view_sales()
        elif choice == "8":
            show_report()
        elif choice == "9":
            make_charts()
        elif choice == "10":
            save_data()
            print("Data saved. Thank you! Exiting...")
            break
        else:
            print("Invalid choice! Please enter 1 to 10.")

if __name__ == "__main__":
    main()
