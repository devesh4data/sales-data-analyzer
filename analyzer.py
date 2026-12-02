import csv
import json


def calculate_revenue(quantity, price):
    revenue = quantity * price
    return revenue


def analyze_sales():
    total_revenue = 0
    total_units = 0
    highest_revenue = 0
    best_product = ""
    product_count = 0

    try:
        with open("sales.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                product = row["product"]
                quantity = int(row["quantity"])
                unit_price = float(row["unit_price"])

                product_count += 1
                revenue = calculate_revenue(quantity, unit_price)

                total_revenue += revenue
                total_units += quantity

                if revenue > highest_revenue:
                    highest_revenue = revenue
                    best_product = product

                print(product, "revenue £:", revenue)

    except FileNotFoundError:
        print("Error: File not found.")
        return

    if product_count == 0:
        print("Error: No products found in the CSV.")
        return

    average_revenue = total_revenue / product_count

    print("Total revenue £:", total_revenue)
    print("Total units:", total_units)
    print("Best product:", best_product)
    print("Highest revenue £:", highest_revenue)
    print("Average revenue £:", average_revenue)

    report = {
        "total_revenue": total_revenue,
        "total_units": total_units,
        "best_product": best_product,
        "highest_revenue": highest_revenue,
        "average_revenue": average_revenue,
    }

    with open("report.json", "w") as file:
        json.dump(report, file, indent=4)


analyze_sales()
