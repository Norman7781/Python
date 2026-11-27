def SplitType(myList):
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


