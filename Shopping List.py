import pandas as pd
import matplotlib.pyplot as plt

shopping_list = pd.DataFrame(columns=["Item", "Quantity", "Price"])

while True:
    print("  📜 MENU")
    print("1️⃣  Add Item")
    print("2️⃣  Update Item")
    print("3️⃣  Remove Item")
    print("4️⃣  View List")
    print("5️⃣  View Spending")
    print("6️⃣  End")

    choice = input(" Enter your choice: ")

    if choice == "1":
        name = input(" Enter item name: ")
        qty = input(" Enter quantity: ")
        price = input(" Enter price per unit: ")

        if qty.isdigit() and price.replace(".", "", 1).isdigit():
            qty = int(qty)
            price = float(price)
            mask = shopping_list["Item"].str.lower() == name.lower()

            if mask.any():
                shopping_list.loc[mask, ["Quantity", "Price"]] = [qty, price]
                print(" Item updated.")
            else:
                shopping_list.loc[len(shopping_list)] = [name, qty, price]
                print(" Item added.")
        else:
            print(" Invalid quantity or price.")

    elif choice == "2":
        name = input(" Enter item name to update: ")
        mask = shopping_list["Item"].str.lower() == name.lower()

        if mask.any():
            qty = input(" New quantity: ")
            price = input(" New price per unit: ")

            if qty.isdigit() and price.replace(".", "", 1).isdigit():
                shopping_list.loc[mask, ["Quantity", "Price"]] = [int(qty), float(price)]
                print(" Item updated.")
            else:
                print(" Invalid input.")
        else:
            print(" Item not found.")

    elif choice == "3":
        name = input(" Enter item name to remove: ")
        mask = shopping_list["Item"].str.lower() == name.lower()

        if mask.any():
            shopping_list = shopping_list[~mask]
            shopping_list.reset_index(drop=True, inplace=True)
            print(" Item removed.")
        else:
            print(" Item not found.")

    elif choice == "4":
        if shopping_list.empty:
            print(" Shopping list is empty.")
        else:
            print(" Shopping List")
            print(shopping_list.to_string(index=False))
            total = (shopping_list["Quantity"] * shopping_list["Price"]).sum()
            print(f" Total cost: Rs. {total:.2f}")

    
    elif choice == "5":
        if shopping_list.empty:
            print(" Shopping list is empty. No data to show.")
        else:
            print(" VIEW SPENDING")
            print("1️⃣  Price")
            print("2️⃣  Quantity")

            opt = input(" Select option: ")

            
            if opt == "1":
                print(" PRICE CHART")
                print("1️⃣  Line Chart")
                print("2️⃣  Bar Chart")

                chart = input(" Select chart type: ")
                price_data = shopping_list["Price"] * shopping_list["Quantity"]

                plt.figure(figsize=(8, 5))

                if chart == "1":
                    plt.plot(shopping_list["Item"], price_data, marker="o")
                    plt.title("Total Price per Item (Line Chart)")

                elif chart == "2":
                    plt.bar(shopping_list["Item"], price_data)
                    plt.title("Total Price per Item (Bar Chart)")

                else:
                    print(" Invalid chart option.")
                    plt.close()
                    continue

                plt.xlabel("Items")
                plt.ylabel("Total Price (Rs)")
                plt.xticks(rotation=45)
                plt.tight_layout()
                plt.show()

            
            elif opt == "2":
                print(" QUANTITY CHART")
                print("1️⃣  Line Chart")
                print("2️⃣  Bar Chart")

                chart = input(" Select chart type: ")

                plt.figure(figsize=(8, 5))

                if chart == "1":
                    plt.plot(shopping_list["Item"], shopping_list["Quantity"], marker="o")
                    plt.title("Quantity per Item (Line Chart)")

                elif chart == "2":
                    plt.bar(shopping_list["Item"], shopping_list["Quantity"])
                    plt.title("Quantity per Item (Bar Chart)")

                else:
                    print(" Invalid chart option.")
                    plt.close()
                    continue

                plt.xlabel("Items")
                plt.ylabel("Quantity")
                plt.xticks(rotation=45)
                plt.tight_layout()
                plt.show()

            else:
                print(" Invalid option.")

    elif choice == "6":
        print(" Goodbye! Happy shopping!")
        break

    else:
        print("❌ Invalid choice.")
