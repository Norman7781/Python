def same(gg):
    Strlist=[]
    Intlist=[]
    Floatlist=[]
    for item in gg:
        if isinstance(gg, str):
            Strlist.append(item)
        elif isinstance(gg, int):
            Intlist.append(item)
        elif isinstance(gg, float):
            Floatlist.append(item)
    print(Strlist)
    print(Intlist)
    print(Floatlist)
Numlist=input("Numlist: ")
print(same(Numlist))