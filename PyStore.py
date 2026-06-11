def PrintAllGames():
     print("|{:<3}|{:<45}|{:<10}|{:<10}|".format("ID","Game","Price(NIS)","Category"))
     print("-"*80)
     for game in catalog:
         print("|{:<3}|{:<45}|{:<10.2f}|{:<10}|".format(game[0],game[1],game[2],game[3]))
def PrintByCategory(Category):
    print("|{:<3}|{:<45}|{:<10}|{:<10}|".format("ID","Game","Price(NIS)","Category"))
    print("-"*80)
    for game in catalog:
        if game[3]==Category:
             print("|{:<3}|{:<45}|{:<10.2f}|{:<10}|".format(game[0],game[1],game[2],game[3]))
def PrintLowerThanPrice(price):
    print("|{:<3}|{:<45}|{:<10}|{:<10}|".format("ID","Game","Price(NIS)","Category"))
    print("-"*80)
    for game in catalog:
        if game[2]<price:
            print("|{:<3}|{:<45}|{:<10.2f}|{:<10}|".format(game[0],game[1],game[2],game[3]))

def PrintByName(name):
     print("|{:<3}|{:<45}|{:<10}|{:<10}|".format("ID","Game","Price(NIS)","Category"))
     print("-"*80)
     for game in catalog:
         if name.lower() in game[1].lower():
             print("|{:<3}|{:<45}|{:<10.2f}|{:<10}|".format(game[0],game[1],game[2],game[3]))
      
def AddToCartByID(id1,cart):
    flag=False
    for game in catalog:
        if game[0]==id1:
            flag=True
            cart.append(game)
            print("Game added successfully")
            break
    if not flag:
          print("Invalid ID,try again!")
def PrintCart():
    if cart:
        print("==Shopping Cart==")
        print("|{:<3}|{:<45}|{:<10}|{:<10}|".format("ID","Game","Price(NIS)","Category"))
        print("-"*80)
        sum1=0
        for game in cart:
             print("|{:<3}|{:<45}|{:<10.2f}|{:<10}|".format(game[0],game[1],game[2],game[3]))
             sum1+=game[2]
        if sum1<100:
            print("Original price: {:.2f} NIS".format(sum1))
            print("Discount:0%")
            print("Discount amount:0.00")
            print("Final price:{:.2f} NIS".format(sum1))
        elif sum1>=100 and sum1<=499.99:
            print("Original price: {:.2f} NIS".format(sum1))
            print("Discount:10%")
            print("Disconut amount:{:.2f} NIS".format(sum1*0.1))
            print("Final price:{:.2f} NIS".format(sum1-sum1*0.1))
        elif sum1>=500 and sum1<=999.99:
            print("Original price: {:.2f} NIS".format(sum1))
            print("Discount:15%")
            print("Discount amount:{:.2f} NIS".format(sum1*0.15))
            print("Final price:{:.2f} NIS".format(sum1-sum1*0.15))
        elif sum1>=1000:
            print("Original price: {:.2f} NIS".format(sum1))
            print("Discount:20%")
            print("Discount amount:{:.2f} NIS".format(sum1*0.2))
            print("Final price:{:.2f} NIS".format(sum1-sum1*0.2))
            
    else:
        print("Cart is empty")
        
            
               
catalog=[
(11,"Battlefield™ 6",299.00,"Action"),
(12,"Squad",105.99,"Action"),
(13,"Arma 3",284.95,"Action"),
(14,"Killing floor 2",119.95,"Action"),
(15,"Tom Clancy's Rainbow Six Siege-Elite Edition",79.00,"Action"),
(16,"PAYDAY™ The Heist",12.19,"Action"),
(21,"Rust",145.00,"Survival"),
(22,"ARK: Survival Ascended",45.00,"Survival"),
(23,"HumanitZ",48.06,"Survival"), 
(24,"Left 4 Dead 2",36.95,"Survival"),
(25,"The Isle",73.95,"Survival"),
(26,"DayZ",239.95,"Survival"),
(31,"New World:Aeternum",144.00,"MMORPG"),
(32,"The Elder Scrolls® Online",21.25,"MMORPG"),
(33,"Buy Guild Wars 2® Starter Pack",73.99,"MMORPG"),
(34,"Path of Exile 2",55.51,"MMORPG"),
(35,"Fallout 76",172.00,"MMORPG"),
(36,"The Quinfall",36.95,"MMORPG")]

cart=[]

while True:
    print("===PyStore Games==")
    print("1.View store games catalog / filters")
    print("2.Search game")
    print("3.Add game to cart")
    print("4.Show cart")
    print("5.Checkout")
    print("6.Exit")
    option=int(input("Choose option: "))
    if option<1 or option>6:
        print("Invalid option try again")
    elif option==1:
               print("==Games catalog filters")
               print("1.Show all games")
               print("2.Show by category")
               print("3.Show games cheaper than(choose price): ")
               print("4.Back to menu")
               option11=int(input("Choose option: "))
               if option11<1 or option11>4:
                   print("Invalid option, try again")
                   continue
               elif option11==1:
                   PrintAllGames()
               elif option11==2:
                    PrintByCategory(str(input("Choose by category Action/Survival/MMORPG: ")))
               elif option11==3:
                    PrintLowerThanPrice(float(input("Choose price: ")))
               elif option11==4:
                    continue
    elif option==2:
        PrintByName(str(input("Enter game name or partial name: ")))
    elif option==3:
        AddToCartByID(int(input("Enter game id requested: ")),cart)
    elif option==4:
        PrintCart()
    elif option==5:
        PrintCart()
        confirm=str(input("Confirm payment: (yes/no): "))
        if confirm=="yes":
            print("Thanks for shopping PyStore Games!")
            cart=[]
            continue
        elif confirm=="no":
            continue
    elif option==6:
        print("Good bye, Have a nice day!")
        break
        
        
        
    
        
    
        
        
                    
                    
                    
            
                   

        
        
        
               
    
    
    





