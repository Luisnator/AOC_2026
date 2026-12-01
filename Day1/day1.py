
import copy
data = []

with open("./day1/data.txt") as f:
  data = [int(x) for x in f.read().split("\n")]

countdict = {}
for x in data:
    if countdict.get(x):
       countdict[x] += 1
    else:
       countdict[x] = 1
countdict_part2 = copy.deepcopy(countdict)

#part1
def findmax(dicto):
    max = 0
    maxkey = 0
    for key, val in countdict.items():
        if val > max:
            max = val
            maxkey = key
    return (maxkey, max)


retval1 = findmax(countdict)
del countdict[retval1[0]]
retval2 = findmax(countdict)
del countdict[retval2[0]]
retval3 = findmax(countdict)
del countdict[retval3[0]]
print(retval1[0]*retval2[0]*retval3[0])

#part2

def findmin(dicto):
    min = 99999999999
    minkey = 0
    for key, val in countdict_part2.items():
        if val < min:
            min = val
            minkey = key
    return (minkey, min)

retval1 = findmin(countdict_part2)
del countdict_part2[retval1[0]]
retval2 = findmin(countdict_part2)
del countdict_part2[retval2[0]]
retval3 = findmin(countdict_part2)
del countdict_part2[retval3[0]]
print(retval1[0]*retval2[0]*retval3[0])

