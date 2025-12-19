
# class inventory:
#     def __init__(self, pro_name, price, quantity):
#         self.pro_name = pro_name
#         self.price = price
#         self.quantity = quantity
        
#     def save_data(self):
#         with open("data.txt", "a") as file:
#             file.write(f"{self.pro_name},{self.price},{self.quantity}\n")
        

# products = []

# while True:
#     print("\n1. Add product")
#     print("2. Remove product")
#     print("3. Show products")
#     print("4. Exit")
#     choice = input("Enter your choice: ")
    
#     if choice == "1":
#         name = input("Product Name: ")
#         price = int(input("Enter price: "))
#         quantity = int(input("Enter quantity: "))
#         new_product = inventory(name, price, quantity)
#         products.append(new_product)
#         new_product.save_data()
#         print("Product added and saved")
        
#     elif choice == "2":
#         name = input("Enter product name to remove: ")
#         found = False
#         for p in products:
#             if p.pro_name == name:
#                 products.remove(p)
#                 print("Product removed")
#                 found = True
#                 break
#         if not found:
#             print("Product not found")
            
#     elif choice == "3":
#         if not products:
#             print("No products found")
#         else:
#             for p in products:
#                 print(p.pro_name, p.price, p.quantity)
            
#     elif choice == "4":
#         print("Exit")
#         break
        
#     else:
#         print("Invalid choice")


import os

class Inventory:
    def __init__(self, pro_name, price, quantity):
        self.pro_name = pro_name
        self.price = price
        self.quantity = quantity
        
    def save_data(self):
        with open("data.txt", "a") as file:
            file.write(f"{self.pro_name},{self.price},{self.quantity}\n")

products = []

# 🔹 Program start par file se data load
if os.path.exists("data.txt"):
    with open("data.txt", "r") as file:
        for line in file:
            line = line.strip()
            if line:
                name, price, qty = line.split(",")
                products.append(Inventory(name, int(price), int(qty)))

while True:
    print("\n1. Add product")
    print("2. Remove product")
    print("3. Show products")
    print("4. Exit")
    choice = input("Enter your choice: ")
    
    if choice == "1":
        name = input("Product Name: ")
        price = int(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
        new_product = Inventory(name, price, quantity)
        products.append(new_product)
        new_product.save_data()
        print("Product added and saved")
        
    elif choice == "2":
        name = input("Enter product name to remove: ")
        found = False

        for p in products:
            if p.pro_name == name:
                products.remove(p)
                found = True
                break

        if found:
            # file ko dobara likho
            with open("data.txt", "w") as file:
                for p in products:
                    file.write(f"{p.pro_name},{p.price},{p.quantity}\n")
            print(" Product removed")
        else:
            print("Product not found")
            
    elif choice == "3":
        if not products:
            print(" No products found")
        else:
            print("\n--- Product List ---")
            for p in products:
                print(p.pro_name, p.price, p.quantity)
            
    elif choice == "4":
        print("Exit")
        break
        
    else:
        print("Invalid choice")
