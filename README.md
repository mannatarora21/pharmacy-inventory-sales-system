# Pharmacy Inventory and Sales Management System

PCS154 Python project (Problem ID 6), Section N.
Team: Prayag Giri Goswami, Nitin Kumar Sahu, Suryansh Singh, Mannat Arora.

A menu-driven Python program to manage a small pharmacy: medicines, stock, sales, bills,
low-stock and expiry warnings, a summary report and Matplotlib charts. Data is saved in text files.

## Run

```
pip install matplotlib
python main.py
```

## Files

| File | Purpose |
| --- | --- |
| main.py | Menu (10 options); imports and joins all modules |
| module1_medicine.py | Medicine base class + Tablet, Syrup, Injection; add/view medicines |
| module2_inventory_sales.py | Purchase, sell (with bill), view stock and sales |
| module3_file_manager.py | Save/load inventory.txt and sales.txt |
| module4_analysis.py | Sales analysis and summary report (report.txt) |
| module5_visualization.py | Bar and pie charts saved as PNG |
| data.py | Shared data and constants |
| utils.py | Custom exceptions and input checks |
| phase2/pharmacy.py | Earlier single-file version (Phase 2) |
