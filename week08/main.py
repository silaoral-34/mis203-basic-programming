from cafe import CATEGORIES, Order
from storage import MENU_FILE, append_order, load_menu, load_orders, save_menu, write_report


def siparis_al(menu):
    customer = input("Customer name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return

    order = Order(len(load_orders()) + 1, customer)
    while True:
        code = input("Item code (or done): ").strip().upper()
        if code == "DONE":
            break
        if code not in menu:
            print("Unknown code.")
            continue
        try:
            qty = int(input("Quantity: ").strip())
        except ValueError:
            print("Enter a whole number.")
            continue
        if qty < 1:
            print("Quantity must be at least 1.")
            continue
        if not menu[code].can_sell(qty):
            print(f"Not enough stock. Available: {menu[code].stock}")
            continue
        order.add(menu[code], qty)
        print(f"Added: {qty} x {menu[code].name}")

    if not order.lines:
        print("Order cancelled (no items).")
        return
    print(order.receipt())
    append_order(order)
    save_menu(menu)


def gecmis_goster():
    orders = load_orders()
    if not orders:
        print("No orders yet.")
        return
    for oid, cust, items, tot in orders:
        print(f"{oid} | {cust} | {sum(items.values())} items | {tot:.2f} TRY")


def rapor_olustur(menu):
    orders = load_orders()
    n = len(orders)
    rev = sum(o[3] for o in orders)
    avg = rev / n if n else 0.0
    sold, cats = {}, {c: 0 for c in CATEGORIES}
    for _, _, items, _ in orders:
        for code, qty in items.items():
            sold[code] = sold.get(code, 0) + qty
            if code in menu:
                cats[menu[code].category] += qty
    best = "none"
    if sold:
        k = max(sold, key=sold.get)
        best = f"{menu[k].name if k in menu else k} ({sold[k]})"
    low = ", ".join(f"{i.name} ({i.stock})" for i in menu.values() if i.stock < 5) or "none"
    lines = [
        f"Orders: {n}", f"Revenue: {rev:.2f} TRY", f"Average order: {avg:.2f} TRY",
        f"Best seller: {best}", "Items sold by category:",
        *[f"  {c}: {cats[c]}" for c in CATEGORIES], f"Low stock: {low}",
    ]
    print("\n".join(lines))
    write_report(lines)
    print("Report saved to data/report.txt")


def main():
    if not MENU_FILE.exists():
        print("data/menu.txt not found. Create it first.")
        return
    menu = load_menu()
    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")
    while True:
        cmd = input("menu / order / history / report / quit: ").strip().lower()
        if cmd == "menu":
            for item in menu.values():
                print(item)
        elif cmd == "order":
            siparis_al(menu)
        elif cmd == "history":
            gecmis_goster()
        elif cmd == "report":
            rapor_olustur(menu)
        elif cmd == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
