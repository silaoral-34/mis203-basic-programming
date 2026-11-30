products = {
    "P101": {"name": "Notebook", "price": 50, "stock": 20},
    "P102": {"name": "Pen", "price": 10, "stock": 50},
    "P103": {"name": "Bag", "price": 500, "stock": 5},
}

while True:
    print("\n1. Show Stock | 2. Sell | 3. Restock | 4. Report | q. Quit")
    choice = input("Choose: ").strip().lower()

    if choice == "1":
        for code, item in products.items():
            print(f"{code} - {item['name']} | Price: {item['price']} | Stock: {item['stock']}")

    elif choice in ("2", "3"):
        code = input("Code: ").strip().upper()
        if code not in products:
            print("Product not found.")
            continue
        try:
            qty = int(input("Quantity: "))
        except ValueError:
            print("Enter a valid number.")
            continue
        if qty <= 0:
            print("Quantity must be positive.")
        elif choice == "2" and qty > products[code]["stock"]:
            print("Not enough stock.")
        elif choice == "2":
            products[code]["stock"] -= qty
            print(f"Sold. Total: {qty * products[code]['price']} | Left: {products[code]['stock']}")
        else:
            products[code]["stock"] += qty
            print(f"Restocked. New stock: {products[code]['stock']}")

    elif choice == "4":
        total_val = 0
        for code, item in products.items():
            val = item["price"] * item["stock"]
            total_val += val
            print(f"{code} - {item['name']} | Stock: {item['stock']} | Value: {val}")
        print("Total value:", total_val)

    elif choice == "q":
        break
    else:
        print("Invalid choice.")

