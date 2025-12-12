import csv
import locale

locale.setlocale(locale.LC_ALL, '')


def load_products(csv_file):
    products = []
    with open(csv_file, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            products.append({
                "id": int(row["id"]),
                "name": row["name"],
                "price": int(row["price"]),
                "quantity": int(row["quantity"]),
                "desc": row["desc"]
            })
    return products


def view_inventory(products):
    header = f"{'#':<4} {'NAME':<25} {'DESCRIPTION':<50} {'PRICE':<12} {'QUANTITY':<8}"
    separator = "-" * 100
    rows = []
    for index, product in enumerate(products, 1):
        row = f"{index:<4} {product['name']:<25} {product['desc']:<50} {locale.currency(product['price'], grouping=True):<12} {product['quantity']:<8}"
        rows.append(row)
    return "\n".join([header, separator] + rows)


if __name__ == "__main__":
    produkter = load_products("spel_lager.csv")

    
    while True:
        print(view_inventory(produkter))
        choice = input("\nPick a game number (or 0 to exit): ")

        if choice == "0":
            break

        if not choice.isdigit() or int(choice) < 1 or int(choice) > len(produkter):
            print("Invalid number!\n")
            continue

        product = produkter[int(choice) - 1]

        print(f"\nName: {product['name']}")
        print(f"Price: {locale.currency(product['price'], grouping=True)}")
        print(f"Quantity: {product['quantity']}")
        print(f"Description: {product['desc']}")
        input("\nPress Enter to continue...")
