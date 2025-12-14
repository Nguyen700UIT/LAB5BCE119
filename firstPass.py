import re



def DeleteComment(lineList): #Hàm có chức năng delete phần comment và các khoảng trắng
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
    pc = 4194304
    listWithoutLabel = []
    cleanLineList = DeleteComment(lineList)

    for currLine in cleanLineList:
        while ":" in currLine:
            label, currLine = currLine.split(':', 1)
            label_table[label.strip()] = pc
            currLine = currLine.strip()
        if currLine != "":
            pc += 4
            listWithoutLabel.append(currLine)


    return label_table, listWithoutLabel
    

def firstPass(lineList, label_table, listWithoutLabel):
    lineListTemp = DeleteComment(lineList)
    label_tableTemp = BuiltLabelTable(lineList)[0]
    listWithoutLabelTemp = BuiltLabelTable(lineList)[1]
    #Cập nhật dữ liệu cho lineList, label_table, listWithoutLabel
    lineList.clear()
    label_table.clear()
    listWithoutLabel.clear()

    lineList.extend(lineListTemp)  
    label_table.update(label_tableTemp)
    listWithoutLabel.extend(listWithoutLabelTemp)


    
    