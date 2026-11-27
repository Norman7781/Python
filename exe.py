def Mylist(n):
    dup=[]
    seen=set()
    for i in n:
        if i not in seen:
            seen.add(i)
            dup.append(i)
        else:
            seen.add(i)
            if i%2==0:
                dup.append(i*10)
            else:
                dup.append(i*20)
    print(n)
    print(dup)
n=[1,1,3,5]
print(n)
n=Mylist(n)
print(n)
