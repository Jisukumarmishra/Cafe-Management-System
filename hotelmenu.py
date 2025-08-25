# define the menu of resturant 
menu = {
    'pizza' : 50,
    'pasta' : 60,
    'paneer' : 90,
    'burger' : 60,
    'salad' : 70,
    'cofee' : 80,
    }
# greeting 
print ( "WELCOME TO MY  PYTHON RESTURANT \n") 
print  ("pizza:  Rs50\nPasta:  Rs60\npaneer: Rs90\nBurger: Rs60\nsalad:  Rs70\ncofee : Rs80\n ")

order_total = 0 

item_1 = input ("Enter the name of the item you want to order " )
if item_1 in menu :
    order_total += menu[item_1]
    print (f"Your item {item_1} has been added to your order ")
    
else:
    print (f"Ordered item {item_1} is not avaialabe yet !")

another_order = input ("Do you Want to add another item ? (Yes/No)")
if another_order == "Yes":
    item_2  = input ("Enter The name of the second item =  ")
    if item_2 in menu :
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to your order " )
    else:
        print(f"Ordered item {item_2} is not available!") 

print(f"The total amount of Items to pay  Rs {order_total}")



