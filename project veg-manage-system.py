#==============================MINI PROJECT===============================#

veg = ['brinjal', 'tomato', 'onion', 'ladysfinger', 'beetroot', 'carrot', 'beans', 'cauliflower', 
       'banana flower', 'potato', 'capsicum', 'bottle gourd', 'pumpkin', 'garlic', 'ginger']
quantity = [10, 20, 13, 15, 18, 11, 14, 12, 15, 15, 10, 12, 13, 14, 15]
cost_price = [10, 9, 15, 20, 10, 15, 20, 10, 20, 25, 15, 10, 10, 25, 20]
sel_price = [20, 15, 25, 30, 20, 25, 30, 20, 30, 35, 25, 20, 20, 35, 30]

# ======= REPORT ======= #
revenue = 0
total_profit = 0

# === ITEMIZED PROFIT === #
item_list = []
qnty_list = []
profit_list = []

# === CUSTOMER DETAILS === #
name_list = []
phone_list = []
customer_amount = []

shop_close = 0
while True:
    if shop_close == 1:
        break
    print()
    print('**** APPLICATION INTERFACES ****')
    print('a. Owner view')
    print('b. Customer view')
    print()

    view = input('<==== Select your view (a/b): ====> ').lower()
    if view == 'a':  # Owner view
        print('** Please enter the Name and Password **')
        name = input(' - > User_name: ')
        pass_word = int(input(' - > Password: '))

        if name == 'Archana' and pass_word == 13579:
            
                print()
                print(' ----- Goto Following ----- ')
                print('1. View the Inventory')
                print('2. Add new items')
                print('3. Remove existing items')
                print('4. Modifying items')
                print('5. View the Customer Details')
                print('6. Shop Closing')
                print('7. Exit')

        while True:
                owner_view = int(input(' <===== Select your option (1/2/3/4/5/6/7): '))
                print()

                if owner_view == 1:  # View inventory
                    print('=' * 10, '>', 'INVENTORY', '<', '=' * 10)
                    print('Vegetables', ' ' * 4, 'Quantity', ' ', 'Cost_price', ' ', 'Selling_price')
                    for data in zip(veg, quantity, cost_price, sel_price):
                        print(data[0], ' - - ', data[1], ' - - ', data[2], ' - - ', data[3])
                    print()
                        

                elif owner_view == 2: # Add item
                    while True:
                                    add_item = input('Which item you want to add: ').lower()
                                    if add_item not in veg:
                                        veg.append(add_item)
                                        qty_add = float(input('How much quantity you want to add: '))
                                        quantity.append(qty_add)
                                        cost_add = int(input('What is the cost price: '))
                                        cost_price.append(cost_add)
                                        sel_add = int(input('What is the selling price: '))
                                        sel_price.append(sel_add)
                                        print()
                                        print(' ** New item', add_item, 'is successfully added ** ')
                                        print()
                                        change = input(' --- Do you want to add any other item (yes/no) --- ').lower()
                                        if change == 'no':
                                            break
                                    else:
                                        print(' * ', add_item, 'is already in your items: ')
                                        print()
                                        print(' ** Adding new items ** ')
                                        print()

                elif owner_view == 3:  # Remove item
                    while True:
                                    remove_item = input('Which item you want to remove: ').lower()
                                    if remove_item in veg:
                                        remove_idx = veg.index(remove_item)
                                        veg.pop(remove_idx)
                                        quantity.pop(remove_idx)
                                        cost_price.pop(remove_idx)
                                        sel_price.pop(remove_idx)
                                        print()
                                        print(remove_item, ' ** Removed successfully ** ')
                                        print()
                                        remv = input(' <--- Do you want to remove any other item (yes/no) ---> ').lower()
                                        if remv == 'no':
                                            break
                                    else:
                                        print(remove_item, 'is not in your inventory')


                elif owner_view == 4:  # Modify item
                    while True:
                            modify_item = input('Which item you want to modify: ').lower()
                            if modify_item in veg:
                                while True:
                                     print()
                                     print('1. Quantity of item')
                                     print('2. Cost price of the item')
                                     print('3. Selling price of the item')
                                     print('4.Exit')
                                     print()
                                     modify_type = input('Choose any one option (1/2/3/4): ')
                                     modify_idx = veg.index(modify_item)

                                     if modify_type == '1':
                                        mdy_qty = float(input('Enter new quantity: '))
                                        quantity[modify_idx] = mdy_qty
                                     elif modify_type == '2':
                                        mdy_cost = int(input('Enter new cost price: '))
                                        cost_price[modify_idx] = mdy_cost
                                     elif modify_type == '3':
                                        mdy_sel = int(input('Enter new selling price: '))
                                        sel_price[modify_idx] = mdy_sel
                                     elif modify_type == '4':
                                         print('Exit')
                                         break
                                     else:
                                        print(' ** Choose the correct modification **')
                                        continue

                                        print()
                                        print(' ** Successfully Updated **')
                                        print()
                                        again = input('Do you want to continue modification (yes/no): ').lower()
                                        print()
                                        if again == 'no':
                                            print(modify_item, '** MODIFICATION SUCCESSFUL **')
                                            print()
                                            break
                                change = input(' <--- Do you have any modification (yes/no): ---> ').lower()
                                if change == 'no':
                                    break
                                else:
                                    print(modify_item, 'is not in your inventory')
                            else:
                                print(' ** Choose the correct type ** ')
                                continue

                            other = input(' <=== Do you want to continue the changes (yes/no): ').lower()
                            if other == 'no':
                                print()
                                print('' * 10, '~ After all changes ~', '' * 10)
                                print()
                                print('=' * 10, '>', 'INVENTORY', '<', '=' * 10)
                                print('Vegetables', ' ' * 4, 'Quantity', ' ', 'Cost_price', ' ', 'Sel_price')
                                for data in zip(veg, quantity, cost_price, sel_price):
                                    print(data[0], '- -', data[1], ' - -', data[2], ' - -', data[3])
                                    print()
                                print(' { { { { { - - THANK YOU - - } } } }')
                                print()
                                break

                elif owner_view == 5:  # Customer details
                    print(' <===== Customer details =====> ')
                    print('Customer_Names', ' ', 'Phone_Numbers', ' ', 'Customers_Amount')
                    for data in zip(name_list, phone_list, customer_amount):
                        print(data[0], '- -', data[1], '- -', data[2])
                    print()

                elif owner_view == 6:  # Shop close
                    profit_amt = sum(profit_list)
                    total_profit = total_profit + profit_amt
                    print()
                    print(' *** REPORT ***')
                    print()
                    print('1. Today total revenue is: ', revenue)
                    print('2. Today cost you invest is: ', revenue - total_profit)
                    print('3. Today total profit is: ', total_profit)
                    print()
                    print(' ~~~ ITEMIZED PROFIT ~~~ ')
                    print()
                    for data in zip(item_list, qnty_list, profit_list):
                        print(data[0], ' --- ', data[1], 'kgs --- ', data[2], 'rupees')
                    print()
                    print(' # # # # # REMAINING ITEMS # # # # # ')
                    print()
                    print('Vegetables', ' '*4, 'Quantity')
                    for data in zip(veg, quantity):
                        print(data[0], '- -', data[1], 'kgs')
                    print()
                    print(' ! ! ! ! ! NOW THE SHOP WILL BE CLOSED ! ! ! ! !')
                    shop_close = 1
                    print()
                   

                elif owner_view == 7:
                    print(' * * * * * YOU ARE EXITED * * * * * ')
                    print()
                    break
                else:
                    print(' < - - - Choose correct option - - - > ')
        else:
            print()
            print(' Invalid user_name and password ')

    elif view == 'b':  # Customer view
        cus_order = []
        order_qnty = []
        cus_amt = []

        while True:
            print()
            print('1. Add items into cart')
            print('2. View the cart')
            print('3. Remove items from the cart')
            print('4. Modify items in the cart')
            print('5. Billing')
            print('6. Exit')
            print()
            cus = input(' Choose any one option (1/2/3/4/5/6): ')
            print()

            if cus == '1':
                while True:
                    print()
                    print(' ~ ~ ~ ~ ~ OUR PRODUCTS ~ ~ ~ ~ ~ ')
                    
                    for data in zip(veg, quantity):
                        print(data[0], '- -', data[1], 'kgs')
                    print()
                    item = input('Which item do you want: ').lower()
                    if item in veg:
                        quat = float(input('How many kgs do you want: '))
                        idx = veg.index(item)
                        if quat <= quantity[idx]:
                            amount = quat * sel_price[idx]
                            cus_order.append(item)
                            order_qnty.append(quat)
                            cus_amt.append(amount)
                            print()
                            print(f' * * * Item {{ {item} }} added to your cart * * * ')
                            quantity[idx] -= quat
                        else:
                            print(' SORRY ', quat, ' OUT OF STOCK ')
                            print(' Available quantity is: ', quantity[idx])
                    else:
                        print(item, 'is not available')
                        continue
                    print()
                    shop_agn = input('Do you want to continue shopping (yes/no): ').lower()
                    if shop_agn == 'no':
                        break

            elif cus == '2':  # view cart
                print()
                print(' ~ ~ ~ ~ ~ YOUR CART ~ ~ ~ ~ ~ ')
                for data in zip(cus_order, order_qnty, cus_amt):
                    print(data[0], ' - - ', data[1], 'kgs - - ', data[2], 'rupees')
                print()

            elif cus == '3':  # remove item
                cart_item = input('Which item do you want to remove: ').lower()
                if cart_item in cus_order:
                    rmo_idx = cus_order.index(cart_item)
                    quant = order_qnty[rmo_idx]
                    mai_idx = veg.index(cart_item)
                    quantity[mai_idx] += quant
                    cus_order.pop(rmo_idx)
                    order_qnty.pop(rmo_idx)
                    cus_amt.pop(rmo_idx)
                    print()
                    print(f' * * * Item {{ {cart_item} }} removed successfully * * * ')
                else:
                    print(cart_item, 'is not in your cart')

            elif cus == '4':  # modify item
                print()
                mfy_item = input('Which item you want to modify: ').lower()
                if mfy_item in cus_order:
                    i_idx = cus_order.index(mfy_item)
                    main_idx = veg.index(mfy_item)
                    m_qnty = float(input('Enter new quantity: '))
                    quantity[main_idx] += order_qnty[i_idx]
                    if m_qnty <= quantity[main_idx]:
                        order_qnty[i_idx] = m_qnty
                        cus_amt[i_idx] = m_qnty * sel_price[main_idx]
                        quantity[main_idx] -= m_qnty
                        print(f' * * * Item {{ {mfy_item} }} modified successfully * * * ')
                        print()
                    else:
                        print('SORRY', m_qnty, 'is not available')
                        print('Available quantity:', quantity[main_idx])
                else:
                    print(mfy_item, 'is not in your cart')

            elif cus == '5':  # billing
                total_amt = sum(cus_amt)
                revenue += total_amt

                for item in cus_order:
                    indx = cus_order.index(item)
                    cost_idx = veg.index(item)
                    item_cost = order_qnty[indx] * cost_price[cost_idx]
                    item_profit = cus_amt[indx] - item_cost

                    if item not in item_list:
                        item_list.append(item)
                        qnty_list.append(order_qnty[indx])
                        profit_list.append(item_profit)
                    else:
                        item_ind = item_list.index(item)
                        qnty_list[item_ind] += order_qnty[indx]
                        profit_list[item_ind] += item_profit
                print()
                print(' ~ ~ ~ PAYMENT METHOD ~ ~ ~ ')
                print()
                cus_name = input(' PLEASE ENTER YOUR NAME: ')
                while True:
                    cus_phone = input(' Enter your phone number: ')
                    if len(cus_phone) == 10 and cus_phone[0] in ['9', '8', '7', '6']:
                        break
                    else:
                        print(' * * * Please enter correct phone number * * * ')

                name_list.append(cus_name)
                phone_list.append(cus_phone)
                customer_amount.append(total_amt)

                print()
                print(' < - - - - - FINAL BILL - - - - - > ')
                print()
                for data in zip(cus_order, order_qnty, cus_amt):
                    print(data[0], ' - - - ', data[1], 'kgs - - -', data[2], 'rupees')
                    print()
                print(' - - - Total amount to pay: {', total_amt, '} rupees only - - - ')
                print()
                
                print(' * * * PAYMENT COMPLETED * * * ')
                print()
                print(' < ~ ~ ~ Please collect the Bill ~ ~ ~ > ')
                print()
                print(' < = = = THANK YOU & VISIT AGAIN = = = > ')
                break

            elif cus == '6':
                print(' EXITED ')
                print()
                print(' * * * * * THANK YOU & VISIT AGAIN * * * * *')
                break

            else:
                print('Choose correct option')

    else:
        print(' Invalid option! Choose correct one ')
