#array to hold menu items
menu = [
    {"category": "Best Sellers", "id": 1, "name": "Imperial Chicken Chop", "price": 79},
    {"category": "Best Sellers", "id": 2, "name": "Chinese-Style Fried Chicken Lauriat", "price": 209},
    {"category": "Best Sellers", "id": 3, "name": "1pc. Chinese-Style Fried Chicken", "price": 101},
    {"category": "Best Sellers", "id": 4, "name": "Halo-Halo Supreme", "price": 77},
    {"category": "Chao Fan", "id": 1, "name": "Siomai Chao Fan", "price": 109},
    {"category": "Chao Fan", "id": 2, "name": "Pork Chao Fan", "price": 55},
    {"category": "Chao Fan", "id": 3, "name": "Beef Chao Fan", "price": 98},
    {"category": "Drinks", "id": 1, "name": "Iced Tea", "price": 72},
    {"category": "Drinks", "id": 2, "name": "Coke", "price": 72},
    {"category": "Drinks", "id": 3, "name": "Sprite", "price": 72},
    {"category": "Drinks", "id": 4, "name": "Bottled Water", "price": 28},
]

customer_order = [] #list to hold customer orders

def welcome_menu(): #welcome menu
    print(r""" 
   \  :  /       \  :  /       \  :  /       \  :  /       \  :  /
`. __/ \__ .' `. __/ \__ .' `. __/ \__ .' `. __/ \__ .' `. __/ \__ .'
_ _\     /_ _ _ _\     /_ _ _ _\     /_ _ _ _\     /_ _ _ _\     /_ _
   /_   _\       /_   _\       /_   _\       /_   _\       /_   _\
 .'  \ /  `.   .'  \ /  `.   .'  \ /  `.   .'  \ /  `.   .'  \ /  `.
   /  |  \       /  :  \       /  :  \       /  :  \       /  |  \
                              WELCOME TO               
                                            
                              CHOWQUEEN
   \  |  /       \  :  /       \  :  /       \  :  /       \  |  /
`. __/ \__ .' `. __/ \__ .' `. __/ \__ .' `. __/ \__ .' `. __/ \__ .'
_ _\     /_ _ _ _\     /_ _ _ _\     /_ _ _ _\     /_ _ _ _\     /_ _
   /_   _\       /_   _\       /_   _\       /_   _\       /_   _\
 .'  \ /  `.   .'  \ /  `.   .'  \ /  `.   .'  \ /  `.   .'  \ /  `.
   /  :  \       /  :  \       /  :  \       /  :  \       /  :  \
""")

def select_order(): #function for customers to view and select their orders
    global customer_order #sets customer_order list to work outside the select_order() function
    categories = [] #list to hold menu categories
    for item in menu: #goes through each item in the menu
        category = item['category'] 
        if category not in categories: #avoids adding similar categories to list
            categories.append(category) 
    
    while True:
        print("Chowqueen's Categories".center(40,"-"))
        for i in range(len(categories)): #prints each category in categories list
            print(f"{i+1}. {categories[i]}")
        print()

        category_choice = int(input("Select a category: ")) #user selects category
        if category_choice <= len(categories): #if the selected category is in range with the number of categories this will run
            index = categories[category_choice - 1] 
            print(f"Chowqueen's {index} Menu".center(40,"-"))
            category_items = [item for item in menu if item['category'] == index] #food items will be displayed in this list
            
            for item in category_items:
                print(f">> {item['id']}. {item['name']} - ₱{item['price']}")
            print("".center(40,"-"))

            order_choice = input("\nWould you like to order from this category? [Y/N]: ").strip().lower() #user prompt to order
            while True: #loop
                if order_choice == "y":
                    order_id = int(input("Enter the ID of your order: ")) #user prompt to enter the id
                    order_items = [item for item in category_items if item['id'] == order_id] #order will be added in this list

                    if order_items:
                        customer_order.append(order_items[0]) #order added to customer_order list or cart
                        print("".center(40,"-"))
                        print(f"{order_items[0]['name']} added to order.")
                    else: 
                        print("".center(40,"-"))
                        print("No item found in this category.") #item id does not exist
                    
                    order_continue = input("\nWould you still like to order? [Y/N]: ").strip().lower() #user prompt to order in the same category
                    
                    if order_continue == "n": 
                        break
                    elif order_choice == "y":
                        continue
                    #conditional statement to handle wrong input
                    else:
                        print("An unexpected error has occured. Please select either 'Y' or 'N'.")
                
                elif order_choice == "n": #exits current category
                    print("Exiting category...")
                    break
                #conditional statement to handle wrong input
                else:
                    print("An unexpected error has occured. Please select either 'Y' or 'N'.")
        #conditional statement to handle wrong input
        else: 
            print("Unexpected error has occured. Please enter the appropriate number.")
        
        #option to return back to main menu
        back_to_main = input("\nReturn to main menu? [Y/N]: ").strip().lower()
        if back_to_main == "y":
            break
        elif back_to_main == "n":
            continue
        else:
            #conditional statement to handle wrong input
            print("An unexpected error has occured. Please select either 'Y' or 'N'.")
        
            

def search_order(): #function to search for a food item
    search_item = input("\nEnter item name: ").strip().lower()
    found = False
    for i in range(len(menu)): 
        item_name = menu[i]['name'].lower() #gets the name of food item in menu list
        if search_item == item_name: #if user input and name of food is equal return item name, price, and category
            item = menu[i]
            print(f"{item['name']} - ₱{item['price']} found at {item['category']}.")

            order_choice = input(f"\n Would you like to add {item['name']} to your order? [Y/N]: ").strip().lower() #user prompt to add searched item to order
            if order_choice == "y": #adds searched item to cart
                customer_order.append(item)
                print("".center(40,"-"))
                print(f"{item['name']} added to order.")
            elif order_choice == "n": #doesn't add searched item to cart
                print("".center(40,"-"))
                print(f"{item['name']} not added to order.")
            else:
                #conditional statement to handle wrong input
                print("An unexpected error has occured. Please select either 'Y' or 'N'")
            found = True
            break
    if not found: #searched item does not exists in menu list
        print(f"No items with the name '{search_item.title()}' found")

def show_order(): #function to show customer their current order along with total price
    if customer_order: #if the customer_order list is not empty this will run
        print("Your Order".center(40,"-"))
        total = 0 
        for item in customer_order: #for each food item in customer's order, print name, price, and total price
            print(f"{item['name']} - ₱{item['price']}")
            total += item['price']
        print(f"\nTotal: ₱{total}")
        print("".center(40,"-"))
    else: #return if customer_order list has no elements
        print("Order list is empty.")

def serve_order(): #function to serve order and clear customer_order list
    if customer_order: #if customer_order list is not empty this will run
        show_order() #print order
        order_confirm = input("\nDone ordering? [Y/N]: ").strip().lower() #user prompt confirming if they are done ordering

        if order_confirm == "y":
            print("Almost Done".center(40,"-"))
            print("[1] Dine in")
            print("[2] Take out")
            print("".center(40,"-"))

            dine_choice = input("\nEnter dining option: ") #user prompt to select dining option
            if dine_choice == "1":
                print("Thanks for ordering! Food will arrive at your table shortly.")
            elif dine_choice == "2":
                print("Thanks for ordering! Kindly wait for your number to be called.")
            else:
                #conditional statement to handle wrong input
                print("An unexpected error has occured. Please enter numbers 1-2")
            customer_order.clear() # clears customer_order list
            return True 
        elif order_confirm == "n": 
            print("Going back to main menu...")
            return False
        else:
            #conditional statement to handle wrong input
            print("An unexpected error has occured. Please enter 'Y' or 'N'.")
            return False
    else: #return if customer_order list has no elements
        print("Order list is empty.")
        return False

def undo_order(): #function to remove last order from list
    if customer_order: #if customer_order list is not empty this will run
        last_item = customer_order[-1] #gets the last item in list
        undo_confirm = input(f"Are you sure you want to remove {last_item['name']}? [Y/N]: ").strip().lower() #user prompt to confirm deletion
        if undo_confirm == "y":
            removed_item = customer_order.pop() #removes the last element and returns it
            print(f"{removed_item['name']} removed from order.")
        elif undo_confirm == "n": #doesn't remove last element
            print(f"{last_item['name']} not removed from order.")
        else:
            #conditional statement to handle wrong input
            print("An unexpected error has occured. Please enter either 'Y' or 'N'.")

def main(): #function to run program
    welcome_menu()
    while True: #loop
        print("What would you like to do?".center(40,"-"))
        print("\n[1] Order")
        print("[2] Search for an item")
        print("[3] Show Order")
        print("[4] Serve Order")
        print("[5] Undo Last Order")
        print("[6] Exit")
        print("".center(40,"-"))
        try:
            choice = input("\nEnter your choice: ") #user prompt to select from given choices
            if choice == "1":
                select_order()
            elif choice == "2":
                search_order()
            elif choice == "3":
                show_order()
            elif choice == "4":
                if serve_order(): #if select_order() is True or completed return the welcome menu
                    welcome_menu()
            elif choice == "5":
                undo_order()
            elif choice == "6":
                print("Thank you for using Chowqueen's Kiosk System.")
                print("Exiting...")
            else:
                #conditional statement to handle wrong input
                print("An unexpected error has occured. Please enter numbers 1-6.")
        except:
            #except statement to handle wrong input
            print("Oh no! An unexpected error has occured. Please try again.")

main() #runs program