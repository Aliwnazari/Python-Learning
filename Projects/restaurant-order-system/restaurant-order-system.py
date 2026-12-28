print("=========================================")
print("            RESTAURANT ORDER             ")
print("=========================================")
name = input("name:").lower().strip()
famely = input("family name:").lower().strip()
phon =int(input("enter phon number:"))
order_topic = {
    "ّFast Food" : False,
    "Traditional Food" : False,
    "Vegetarian Food" : False,
    "Salads" : False,
    "Cokes or coffes" : False
}
fast_food = {
    "Margherita": 0,
    "Pepperoni": 0,
    "Neapolitan": 0,
    "Buffalo chicken": 0
}
traditional_food = {
    "Kebab": 0,
    "Ghormeh sabzi": 0,
    "Zereshk rice": 0,
    "Dizi": 0
}
vegetarian_food = {
    "Ratatouille": 0,
    "Vegetable Pasta": 0,
    "Hummus": 0,
    "Lentil Soup": 0
}
salad_list = {
    "Garden salad": 0,
    "Pasta salad": 0,
    "Chicken salad": 0,
    "Mixed green salad": 0
}
coke_list = {
    "Coca-cola": 0,
    "Pepsi": 0,
    "Nescofe": 0,
    "Beer": 0
}
Checkout = False
while True:
    print("1.Fast food ","\n","2.Traditional food ","\n","3.Vegetarian food ","\n","4.Checkout ","\n","5.Exit ","\n")
    order = input("What do you want to eat? ").lower().strip()
    if order in ("1","f","fast","fast food"):
        print("1.Margherita ","\n","2.Pepperoni ","\n","3.Neapolitan ","\n","4.Buffalo chicken","\n","5.Erase","\n")
        order_topic["ّFast Food"] = True
        fast_order = input("which ones? ").lower().strip()
        if fast_order in ("1","m","margherita"):
            fast_food["Margherita"] += int(input("And how many? "))
        elif fast_order in ("2","p","pepperoni"):
            fast_food["Pepperoni"] += int(input("And how many? "))
        elif fast_order in ("3","n","neapolitan"):
            fast_food["Neapolitan"] += int(input("And how many? "))
        elif fast_order in ("4","b","buffalo","buffalo chicken"):
            fast_food["Buffalo chicken"] += int(input("And how many? "))
        elif fast_order in ("5","e","erase"):
            order_topic["ّFast Food"] = False
            if any(value > 0 for value in fast_food.values()):
                order_topic["ّFast Food"] = True
            continue
        ask_forcountinue = input("want to order more(y/n)? ")
        if ask_forcountinue in ("1","y","yes"):
            continue
        else:
            Checkout = True
    elif order in ("2","t","traditional","traditional food"):
        print("1.Kebab ","\n","2.Ghormeh sabzi ","\n","3.Zereshk rice ","\n","4.Dizi","\n","5.Erase","\n")
        order_topic["Traditional Food"] = True
        traditional_order = input("which ones? ").lower().strip()
        if traditional_order in ("1","k","kebab"):
            traditional_food["Kebab"]["count"] += int(input("And how many? "))
        elif traditional_order in ("2","g","ghormeh","ghormeh sabzi"):
            traditional_food["Ghormeh sabzi"]["count"] += int(input("And how many? "))
        elif traditional_order in ("3","z","zereshk","zereshk rice"):
            traditional_food["Zereshk rice"]["count"] += int(input("And how many? "))
        elif traditional_order in ("4","d","dizi"):
            traditional_food["Dizi"]["count"] += int(input("And how many? "))       
        if traditional_order in ("5","e","erase"):
            order_topic["Traditional Food"] = False
            if any(value > 0 for value in traditional_food.values()):
                order_topic["Traditional Food"] = True
            continue
        ask_forcountinue = input("want to order more(y/n)? ")
        if ask_forcountinue in ("1","y","yes"):
            continue
        else:
            Checkout = True
    elif order in ("4","c","checkout","0","n","no"):
        Checkout = True
    elif order in ("5","e","exit"):
        exit()

    if Checkout == True :           
        while True:
            ask_salad = input("Do you want salads(y/n)? ").lower().strip()
            if ask_salad in ("1","y","yes"):
                print("1.Garden salad ","\n","2.Pasta salad ","\n","3.Chicken salad","\n","4.Mixed green salad","\n","5.Erase","\n")
                salad_order = input("Which ones? ").lower().strip()
                order_topic["Salads"] = True
                if salad_order in ("1","g","garden","garden salad"):
                    salad_list["Garden salad"] += int(input("And how many? "))
                elif salad_order in ("2","p","pasta","pasta salad"):
                    salad_list["Pasta salad"] += int(input("And how many? "))
                elif salad_order in ("3","c","chicken","chicken salad"):
                    salad_list["Chicken salad"] += int(input("And how many? "))
                elif salad_order in ("4","m","mixed","green","mixed green salad"):
                    salad_list["Mixed green salad"] += int(input("And how many? "))
                if salad_order in("5","e","erase"):
                    order_topic["Salads"] = False
                    if any(value > 0 for value in salad_list.values()):
                        order_topic["Salads"] = True
                    continue
            elif ask_salad in("0","n","no"):
                break
        pass
        while True:
            ask_coke = input("Do yo want cokes or coffes(y/n)? ").lower().strip()
            if ask_coke in ("1","y","yes"):
                print("1.Coca-cola ","\n","2.Pepsi ","\n","3.Nescofe","\n","4.Beer","\n","5.Erase","\n")
                coke_order = input("Which ones? ").lower().strip()
                order_topic["Cokes or coffes"] = True
                if coke_order in ("1","c","coca","coca-cola"): 
                    coke_list["Coca-cola"] += int(input("And how many? "))
                elif coke_order in ("2","p","pepsi"):
                    coke_list["Pepsi"] += int(input("And how many? "))
                elif coke_order in ("3","n","nescofe"):
                    coke_list["Nescofe"] += int(input("And how many? "))
                elif coke_order in ("4","b","beer"):
                    coke_list["Beer"] += int(input("And how many? "))
                if coke_order in("5","e","erase"):
                    order_topic["Cokes or coffes"] = False
                    if any(value > 0 for value in coke_list.values()):
                        order_topic["Cokes or coffes"] = True
                    continue
            elif ask_coke in ("0","n","no"):
                break
        pass 

        print("=========================================")
        print(f"           {name +" "+ famely} ORDER           ")
        print("=========================================")
        topics = []
        for topic, orderd in order_topic.items():
            if orderd:
                topics.append(topic)
        print(f"your Topic: ", ", ".join(topics))
        for ffood,fcount in fast_food.items():
            if fcount > 0:
                print(f"your food: {ffood}   Number: {fcount}")
            else:
                pass
        for tfood, tcount in traditional_food.items():
            if tcount > 0:
                print(f"your food: {tfood}   Number: {tcount}")
            else:
                pass
        for vfood, vcount in vegetarian_food.items():
            if vcount > 0:
                print(f"your food: {vfood}   Number: {vcount}")
            else:
                pass
        print("The rest of the order")
        print("-----------------------------------------")
        for salad, scount in salad_list.items():
            if scount > 0:
                print(f"your salad: {salad}   Number: {scount}")
            elif scount < 0:
                print("your salad: NO   Number: NO")
        for coke, ccount in coke_list.items():
            if ccount > 0:
                print(f"your coke: {coke}   Number: {ccount}")
            elif ccount < 0:
                print("your coke: NO   Number: NO")
        break