#week7 ass1
def napp():
    word=list(input("Enter word: ").split())
    count=0
    for i in word:
        if len(i)>=4 and i[-1]==i[0]:
            count+=1
    print(f'total requirement meets: {count}')

#week7 ass2 
def duli():
    inpu=input("Input: ").split()
    seen=set()
    gg=[]
    for i in inpu:
        if i not in seen:
            gg.append(i)
            seen.add(i)
    print(" ".join(gg))

#week7 ass3
def run():
    gg=list((input("input: ").split()))
    value=int(input("Enter a value for n: "))
    seen=[]
    for i in gg:
        if i ==" ":
            i.remove()
        else:
            for j in range(1, value + 1):
                seen.append(i.upper() + str(j))
    print(" ".join(seen))

#weeek8 exe1
def dum(list_1, list_2):
    for i in list_1:
        if i in list_2:
            print("Yes")
        else:
            print("No")
    
    return list_1, list_2

#week8 exe4
def sup(list_1,list_2,list_3):
    num=[]
    for i in list_2:
       num.append(i)
    for i in range(1, len(list_1)-1):
        num.append(list_1[i])
    for i in list_3:
        num.append(i)
    print(num)

#week8 exe2
def same(gg):
    strlist=[]
    intlist=[]
    floatlist=[]
    for item in gg:
        if isinstance(item, str):
            strlist.append(item)
        elif isinstance(item, int):
            intlist.append(item)
        elif isinstance(item, float):
            floatlist.append(item)
    print(strlist)
    print(intlist)
    print(floatlist)
#same([1,2,3,4.5,'five',4])

#week8 ass1
def ff(list_1,list_2):
    go=[]
    no=[]
    nice=[]
    nonice=[]
    seen=set()
    seen2=set()
    for i in list_1:
        if i not in seen:
            go.append(i)
            seen.add(i)
    for i in list_2:
        if i not in seen2:
            no.append(i)
            seen2.add(i)
    if len(list_1)<len(list_2):
        for i in go:
            if i in no:
                nice.append(i)
        if len(nice)==len(list_1):
            print(f"Yes{list_1}appers in {list_2}")
        elif len(nice)<len(list_1) and len(nice)!=0:
            print(f"No all{list_1}appers in {list_2}")
        elif len(nice)==0:
            print(f"No{list_1}appers in {list_2}")
    elif len(list_2)<len(list_1):
        for i in no:
            if i in go:
                nonice.append(i)
        if len(nonice)==len(list_2):
            print(f"Yes{list_2}appers in {list_1}")
        elif len(nonice)<len(list_2)and len(nonice)!=0:
            print(f"No all{list_2}appers in {list_1}")
        elif len(nonice)==0:
            print(f"No{list_2}appers in {list_1}")
    return list_1, list_2

#week9 exe1
def MyBio(name, surname, age):
    name=name.capitalize()
    surname=surname.capitalize()
    if age>70:
        print(f"Dear {name} {surname}, please stay at home as mush as you can")
    if age<5:
        print(f"Dear {name} {surname}, you should stay at home to avoid Covid-19")
    return name, surname, age

#week9 exe2
def DoubleTriple(x):
    return x,x*2,x*3
#myfunction=int(input("Enter a any number: "))
#print(DoubleTriple(str(myfunction)))

#week9 exe3
def FindSumAvg(list_x):
    sum=0
    for i in list_x:
        sum+=i
    return sum, sum/len(list_x)
#mylist=[1,2,3,4,5,6,7,8,9]
#print(FindSumAvg(mylist))

#week9 exe4
def MergAndSort(list1, list2):
    sume=[]
    for i in list1:
        sume.append(i)
    for i in list2:
        sume.append(i)
    sume.sort()
    sume.reverse()
    print(sume)
#MergAndSort([1,4,6],[2,3,5,7])
gg=[1,4,6]
gh=[2,3,5,7]
#MergAndSort(gg, gh)

#week9 exe5
def Only(input):
    even=[]
    odd=[]
    for i in input:
        if i%2==0:
            even.append(i)
        elif i%2!=0:
            odd.append(i)
    print (even)
    print (odd)
#input=[1,2,3,4,5,6,7]
#Only(input)

#week9 ass1
def SplitType(strlist):
    digit=[]
    char=[]
    new=''
    new2=''
    for i in strlist:
        for j in i:
            a=ord(j)
            if 65<= a<=122:
                new1+= j
            if 48<= a <=57:
                new+= j
    digit.append(new)
    char.append(new1)
    print (f'list of digit={digit}\n list of char={char}')
#originalist= [str(originalist) for originalist in input("Enter input: ").split(',')]
#SplitType(originalist)

#week9 asss2
def DistanceConversion(input):
    str=''
    go=0
    for item in input:
        if isinstance(item, str):
            str.append(item)
        if isinstance(item, int):
            go+=item
    if str=='km':
        go=go*2
    elif str=='mi':
        go=go*3
    print(f'{input}is equal to {go}{str}')
#gen=input("Enter a distance: ")
#DistanceConversion(gen)

#week9 ass2 
def Distance(user):
    sure=user[:-2]
    sure=float(sure)
    no=user[-2:]

    if no =="km":
        mile=sure*0.621371
        new1="mi"
        print(f'{user} is equal to {mile}{new1}')
    if no=="mi":
        mile=sure*1.60394
        new2="km"
        print(f'{user} is equal to {mile}{new2}')
#user=input("Enter a distance: ")
#user=user.lower()
#Distance(user)

#week10 ass1
#module
def SplitType(mylist):
    intList = [item for item in myList if isinstance(item, int)]
    strList = [item for item in myList if isinstance(item, str)]
    return intList, strList

def ListofOdd(numList):
    if len(numList) == 0:
        return []
    elif numList[0] % 2 != 0:
        return [numList[0]] + ListofOdd(numList[1:])
    else:
        return ListofOdd(numList[1:])

def ReturnAllNum(numList, outList=[]):
    if len(numList) == 1:
        outList.append(numList[0])
        return outList
    else:
        outList.append(numList[0])
        return ReturnAllNum(numList[1:], outList)

def RemoveDuplicate(numList, resultList):
    if not numList:
        return resultList
    elif numList[0] not in resultList:
        resultList.append(numList[0])
        return RemoveDuplicate(numList[1:], resultList)
    else:
        return RemoveDuplicate(numList[1:], resultList)

def KeepTwoDup(numList):
    resultList = []
    seen = set()
    seen2 = set()

    for num in numList:
        if num not in seen:
            seen.add(num)
            resultList.append(num)
        elif num not in seen2:
            seen2.add(num)
            resultList.append(num)

    return resultList

#module file
from MyOwnFunctions import SplitType, ListofOdd, KeepTwoDup

myList = [1, 'Two', 3, 'Four', 5, 6, 'Seven ']
intList, strList = SplitType(myList)
#print("intList ->", intList)
#print("strList ->", strList)


numList = [1, 2, 2, 2, 3, 4, 5, 5, 5, 1, 2, 3, 3]
oddList = ListofOdd(numList)
#print("oddList ->", oddList)


numList = [1, 2, 2, 2, 3, 4, 5, 5, 5, 1, 2, 3, 3]
twoDupList = KeepTwoDup(numList)
#print("twoDupList ->", twoDupList)

#week11 ass1:
def binary_to_decimal(binary_str):
    if not binary_str or binary_str[0] == '0':
        raise ValueError("Invalid input: The binary string must not be empty and should not start with '0'")

    decimal = 0
    power = len(binary_str) - 1

    for digit in binary_str:
        if digit not in ('0', '1'):
            raise ValueError("Invalid input: The binary string must contain only '0' or '1'")
        
        decimal += int(digit) * (2 ** power)
        power -= 1

    return decimal

binary_str = "101010"
#try:
    #decimal_result = binary_to_decimal(binary_str)
    #print(f"The decimal representation of {binary_str} is: {decimal_result}")
#except ValueError as e:
    #print(e)

#week11 ass2
def easyEncrypt(letter, shift):
    new_strs = []

    for character in letter:
        c = (ord(character)+shift)
        new_strs.append(chr(c))
    return ''.join(new_strs)

def easyDecrypt(letter,shift):
    new_str = []

    for character in letter:
        c = (ord(character)-shift)
        new_str.append(chr(c))
    return ''.join(new_str)

#letter = input("Enter a sentence to encrypt:")
#shift = int(input('How many shifts: '))

#enMsg = easyEncrypt(letter, shift)
#print(f'Original message:  {letter}.')
#print(f'Encrypted message: {enMsg}.')
#deMsg = easyDecrypt(enMsg, shift)
#print(f'Decrypted message: {deMsg}.')
    

#week12
#bubble sort
list = [["Apple",35], ["Orange", 42], ["Strawberry", 22], ["Guava", 44], ["Grape", 66]]
def bubblesort(ls):
    n = len(ls)
    for i in range(n):
        for j in range(0, n-i-1):
            if ls[j][1] > ls[j+1][1]:
                ls[j], ls[j+1] = ls[j+1], ls[j]
    return ls
print(bubblesort(list))

#week12 bubble sort #2
def buble(sort):
    n=len(sort)-1
    for i in range(1, n):
        if sort[i]> sort[i+1]:
            sort[i], sort[i+1]=sort[i+1], sort[1]
    return sort
#print(buble([1,4,3,5,6,2,8]))


    
        
        

    


    
    
    
    
                


            
