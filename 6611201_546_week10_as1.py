from MyOwnFunctions import SplitType, ListofOdd, KeepTwoDup

myList = [1, 'Two', 3, 'Four', 5, 6, 'Seven ']
intList, strList = SplitType(myList)
print("intList ->", intList)
print("strList ->", strList)


numList = [1, 2, 2, 2, 3, 4, 5, 5, 5, 1, 2, 3, 3]
oddList = ListofOdd(numList)
print("oddList ->", oddList)


numList = [1, 2, 2, 2, 3, 4, 5, 5, 5, 1, 2, 3, 3]
twoDupList = KeepTwoDup(numList)
print("twoDupList ->", twoDupList)
