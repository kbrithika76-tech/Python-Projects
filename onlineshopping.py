#--------ONLINE SHOPPING CART----------
products = {"pen": 20, "bag": 600, "book": 100, "pencil": 10}
cart = []
quantity = {}
while True:
    print("\n1. Display Products")
    print("2. Add Product")
    print("3. Remove Product")
    print("4. Display Unique Products")
    print("5. Display Quantity")
    print("6. Total Bill")
    print("7. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        print("Available Products:", products)
    elif ch == 2:
        name = input("Enter product name: ").strip().lower()
        if name in products:
            cart.append(name)
            if name in quantity:
                quantity[name] = quantity[name] + 1
            else:
                quantity[name] = 1
            print("Product added successfully")
        else:
            print("Product not available")
    elif ch == 3:
        name = input("Enter product name: ").strip().lower()
        if name in cart:
            cart.remove(name)
            quantity[name] = quantity[name] - 1
            if quantity[name] == 0:
                del quantity[name]

            print("Product removed successfully")
        else:
            print("Product not found")
    elif ch == 4:
        unique = set(cart)
        print("Unique Products:", unique)
    elif ch == 5:
        print("Product Quantity:", quantity)
    elif ch == 6:
        total = 0
        for i in quantity:
            total = total + products[i] * quantity[i]
        print("Total Amount:", total)
        if total > 1000:
            discount = total * 10 / 100
            total = total - discount
            print("Discount:", discount)
        print("Final Bill:", total)
    elif ch == 7:
        print("Thank you for shopping!")
        break
    else:
        print("Invalid choice")
