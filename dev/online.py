products = []
cart = []
next_id = 1  
while True:
    print("\nMenu")
    print("1. Add product")
    print("2. Delete product")
    print("3. Show products")
    print("4. Add to cart (using product ID)")
    print("5. View cart")
    print("6. Checkout")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            name = input("Enter product name: ")
            price = float(input("Enter product price: ₹"))
            products.append({
                "id": next_id,
                "name": name,
                "price": price
            })
            print(f"Product added with ID: {next_id}")
            next_id += 1

        case 2:
            pid = int(input("Enter product ID to delete: "))
            for p in products:
                if p["id"] == pid:
                    products.remove(p)
                    print("Product deleted.")
                    break
            else:
                print("Product not found.")

        case 3:
            if not products:
                print("No products available.")
            else:
                print("\nAvailable Products:")
                for p in products:
                    print(f"ID: {p['id']} | {p['name']} - ₹{p['price']}")

        case 4:
            pid = int(input("Enter product ID: "))
            qty = int(input("Enter quantity: "))
            for p in products:
                if p["id"] == pid:
                    cart.append({
                        "id": p["id"],
                        "name": p["name"],
                        "price": p["price"],
                        "qty": qty
                    })
                    print("Product added to cart.")
                    break
            else:
                print("Invalid product ID.")

        case 5:
            if not cart:
                print("Cart is empty.")
            else:
                print("\nCart Items:")
                for item in cart:
                    total = item["price"] * item["qty"]
                    print(f"{item['name']} - ₹{item['price']} x {item['qty']} = ₹{total}")
        case 6:
            if not products:
                print("No products available.")
            else:
                print("\nAvailable Products:")
                for p in products:
                    print(f"ID: {p['id']} | {p['name']} - ₹{p['price']}")
            total_cart = 0
            print("\nBill Details:")
            for item in cart:
                item_total = item["price"] * item["qty"]
                total_cart += item_total
                print(f"{item['name']} - ₹{item['price']} x {item['qty']} = ₹{item_total}")
            print(f"\nTotal cart value: ₹{total_cart:.2f}")
            if total_cart > 5000:
                discount = total_cart * 0.10
                final_amount = total_cart - discount
                print(f"Discount applied (10%): ₹{discount:.2f}")
            else:
                final_amount = total_cart
                print("No discount applied.")

            print(f"Final payable amount: ₹{final_amount:.2f}")
        case 7:
            print("Exiting program.")
            break
        case _:
            print("Invalid choice.")
