with open("./Day2/data.txt") as f:
    data = f.read().strip()

colors = "roygbv"

def travel(curpos, nextChar):
    curoffset = 1

    while True:
        nextpos = curpos + curoffset

        if colors[nextpos % 6] == nextChar:
            return (nextpos, curoffset)

        curoffset += 1


def sequence(sequenceword):
    pos = 0
    distance = 0

    for w in sequenceword:
        retval = travel(pos, w)
        pos = retval[0]
        distance += retval[1]

    return distance

red = ""
orange = ""
green = ""
blue = ""
violet = ""
yellow = ""


for x in data:
    if x == "r":
        red += "r"
    if x == "g":
        green +="g"
    if x == "b":
        blue+= "b"
    if x == "v":
        violet+= "v"
    if x == "y":
        yellow += "y"
    if x == "o":
        orange+= "o"
    
data2 = red+violet+blue+green+yellow+orange


print(sequence(data2))