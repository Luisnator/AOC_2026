import copy
data = []

with open("./Day3/data.txt") as f:
  data = [x for x in f.read().split("\n")]

print(data)


count = 0
def checkBox(pos, distance):
    if distance == 0:
       print("should not be")
    try:
        if data[pos[0]+distance][pos[1]] == "#":
            if data[pos[0]+distance][pos[1]+distance] == "#":
                return True
            else:
                return False
        else:
            return False
    except:
       return False

    
for index0, x in enumerate(data):
  for index, y in enumerate(x):
    if y == "#":
      for index2, y2 in enumerate(x):
        if (index2 > index) and (y2 == "#"):
            found = checkBox((index0,index), index2-index)
            if found:
               count += 1

print(count)

count2 = 0

def checkBox2(pos, distance):
    try:
        if data[pos[0]+distance[1]][pos[1]-distance[0]] == "#":
            newpos = (pos[0]+distance[1]),(pos[1]-distance[0])
            if (newpos[0] < 0) or (newpos[1] < 0):
               return False
            if data[newpos[0]+distance[0]][newpos[1]+distance[1]] == "#":
                return True
            else:
                return False
        else:
            return False
    except:
       return False

for index, x in enumerate(data):
   for index1, y in enumerate(x):
      for index2, x1 in enumerate(data):
         for index3, y1 in enumerate(x1):
            if y == "#":
               if (index3 > index1) and (index2 >= index) and (y1=="#"):
                  found = checkBox2((index,index1),(index2-index,index3-index1))
                  if found:
                     count2 += 1

print(count2)