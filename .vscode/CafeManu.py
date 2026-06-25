#Define the manu of resturent
Manu = {
    'Regular Tea':15,
    'Milk Tea': 20,
    'Coffee':25,
    'Cold Coffee':50,
    'Cappuccino':60,
    'Veg Sandwich':50,
    'Cheese Sandwich':70,
    'Chicken Sandwich':25,
    'Egg Toast':25,
    'Butter Toast':30,
    'Veg Burger':60,
    'Cheese Burger':80,
    'Chicken Burger':100,
    'Veg Roll':50,
    'Egg Roll':60,
    'Chicken Roll':80,
    'Maggi':40,
    'Cheese Maggi':65,
    'Ice-Cream Cup':50,
}

#Greet
print("Welcome to CAMPUS CAFE")
print("""Regular Tea — ₹15/-
      Milk Tea — ₹20/-
      Coffee — ₹25/-
      Cold Coffee — ₹50/-
      Cappuccino — ₹60/-
      Veg Sandwich — ₹50/-
      Cheese Sandwich — ₹70/-
      Chicken Sandwich — ₹25/-
      Egg Toast — ₹25/-
      Butter Toast — ₹30/-
      Veg Burger — ₹60/-
      Cheese Burger — ₹80/-
      Chicken Burger — ₹100/-
      Veg Roll — ₹50/-
      Egg Roll — ₹60/-
      Chicken Roll — ₹80/-
      Maggi — ₹40/-
      Cheese Maggi — ₹60/-
      Ice-Cream Cup — ₹50/-""")


order_total = 0
item_1 = input("Enter the name of item you want to order =").strip().title()
if item_1 in Manu:
    order_total += Manu[item_1]
    print(f"Your item {item_1} has been added to your order")
else:
    print(f"Ordered item {item_1} is not available yet!")

another_order = input("Do you want to add another item? (Yes/NO) ").strip().title()
if another_order == "Yes":
    item_2 = input("Enter the name of second item you want to order =").strip().title()
    if item_2 in Manu:
        order_total += Manu[item_2]
        print(f"Your item {item_2} has been added to your order")
    else:
        print(f"Ordered item {item_1} is not available yet!")

print(f"The total amounts of item is {order_total}")
