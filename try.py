def shoppig(product, quantity, price):
    product=input("Enter a product name: ")
    quantity=int("Enter a quantity: ")
    price=int("Enter a price: ")
    ID=1
    shoping=[]
    shopping.append([ID,product,quantity,price])
    form=(f"ID\t\tProduct\t\tQuantity\t\tPrice\t\tSubtotal")
    print("="*50)
    print(form)
    for i in shopping:
        print(f"{i[0]}\t\t{i[1]}\t\t{i[2]}\t\t{i[3]}\t\t{i[2]*i[3]}")
    print("="*50)
    option=("To continue press:1\nTo delte item press:2\nTo change item press:3")
    choice=int(input("Press: "))
    while choice!=0:
        if choice==1:
            ID+=1
            product=input("Enter a product name: ")
            quantity=int("Enter a quantity: ")
            price=int("Enter a price: ")
            shopping.append([ID,product,quantity,price])
        print(option)
        print(choice)
        if choice==2:
            dee=int(input("Enter ID to delete: "))
            del(shopping[dee-1])
        
        elif choice==3:
            ID+=1
            sh=int(input("Enter to update item: "))
            product=input("Enter a product name: ")
            quantity=int("Enter a quantity: ")
            price=int("Enter a price: ")
            shopping[sh-1][1]=product
            shopping[sh-1][2]=quantity
            shopping[sh-1][3]=price
            shopping.append([ID,product,quantity, price])
    else:
        print("="*50)
