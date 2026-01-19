import pandas as pd
import matplotlib.pyplot as plt
shopping_list = pd.DataFrame(columns=["Item", "Quantity", "Price"])

while True:
    print("🛍 MENU")
    print("1️⃣  Add Item")
    print("2️⃣  Update Item")
    print("3️⃣  Remove Item")
    print("4️⃣  View List")
    print("5 View spending")
    print("0  End")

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
        plt.plot(shopping_list["Item"],shopping_list["Price"]*shopping_list["Quantity"])
        plt.title("Spending productwise price")
        plt.xticks(shopping_list["Item"])
        plt.yticks([100,200,300,400,500,600,700,800,900,1000,1100,1200,1300,1400,1500,1600,1700,1800,1900,2000])
        plt.xlabel("Product Items")
        plt.ylabel("Price")
        plt.savefig("spending-pricewise.png")
        plt.show()

    elif choice == "6":
        print(" Goodbye! Happy shopping!")
        break

    else:
        print("❌ Invalid choice.")
