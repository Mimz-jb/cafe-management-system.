# Cafe Management System

This is a simple command-line cafe program I made in Python for my coursework. It lets a user check the menu, start a customer order, add items, calculate the bill with tax, and save receipts to a text file.

## Project Files
- `main.py` - runs the main menu loop in the terminal
- `manager.py` - has the `Cafemanager` class to load `menu.txt`, create orders, search for items, and save receipts/bills
- `models.py` - has the `MenuItem`, `order`, and `bill` classes
- `menu.txt` - text file with menu items (`id,name,price,available`)
- `sales.txt` - stores saved receipts
- `bills.txt` - stores saved bills

## How to Run It
1. Open the folder in your terminal or VS Code.
2. Make sure `menu.txt` is in the same folder.
3. Run:
```bash
python main.py
```
4. Type a number from 1 to 5 to use the menu.
