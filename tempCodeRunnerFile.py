import re

def DeleteComment(lineList):
    newList = []
    for line in lineList:
    #Trả về phần tử thứ nhất của list tách comment là phần code
        line = line.split('#')[0].strip()
    #Bỏ trường hợp chỉ có comment hay chỉ có khoảng trắng 
        if line != "":
            newList.append(line) #push_back
    return newList

def BuiltLabelTable(lineList):
    label_table = {}
    pc = 0

    cleanLineList = DeleteComment(lineList)

    for currLine in cleanLineList:
    while ":" in currLine:
       label, currLine = currLine.split(':', 1)
       label_table[label.strip()] = pc
       currLine = currLine.strip()
    if currLine != "":
        pc = pc + 4


    return label_table

