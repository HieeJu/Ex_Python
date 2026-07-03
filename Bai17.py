list1 = [10, 20, 25, 30, 35]
list2 = [40, 45, 60, 75, 90]
def meger (list1, list2):
    list = []
    for x in list1:
        if x % 2 != 0:
            list.append(x)
    for y in list2:
        if y % 2 ==0:
            list.append(y)
    print(list)
    return list
meger(list1, list2)

