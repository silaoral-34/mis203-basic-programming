from pathlib import Path
from cafe import CATEGORIES, MenuItem

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}
    f = open(MENU_FILE, "r", encoding="utf-8")
    satir_no = 0
    for line in f:
        satir_no += 1
        line = line.strip()
        if not line:
            continue
        parcalar = line.split("|")
        if len(parcalar) != 5 or parcalar[2] not in CATEGORIES:
            print("Skipped line " + str(satir_no) + ": " + line)
            continue
        try:
            urun = MenuItem(parcalar[0].upper(), parcalar[1], parcalar[2], float(parcalar[3]), int(parcalar[4]))
            menu[urun.code] = urun
        except ValueError:
            print("Skipped line " + str(satir_no) + ": " + line)
    f.close()
    return menu


def save_menu(menu):
    DATA.mkdir(parents=True, exist_ok=True)
    f = open(MENU_FILE, "w", encoding="utf-8")
    for item in menu.values():
        f.write(item.to_line() + "\n")
    f.close()


def append_order(order):
    DATA.mkdir(parents=True, exist_ok=True)
    f = open(ORDERS_FILE, "a", encoding="utf-8")
    f.write(order.to_line() + "\n")
    f.close()


def load_orders():
    if not ORDERS_FILE.exists():
        return []
    orders = []
    f = open(ORDERS_FILE, "r", encoding="utf-8")
    for line in f:
        line = line.strip()
        if not line:
            continue
        parcalar = line.split("|")
        items = {}
        if parcalar[2]:
            for cift in parcalar[2].split(","):
                kod, adet = cift.split(":")
                items[kod.upper()] = int(adet)
        orders.append((int(parcalar[0]), parcalar[1], items, float(parcalar[3])))
    f.close()
    return orders


def write_report(lines):
    DATA.mkdir(parents=True, exist_ok=True)
    f = open(REPORT_FILE, "w", encoding="utf-8")
    for line in lines:
        f.write(line + "\n")
    f.close()
