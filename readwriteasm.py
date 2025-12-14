import re

#Đọc file input ASM
def readASMFile(input):
    with open(input, 'r', encoding="utf-8") as file:
        lines = file.readlines()
    return lines

#Ghi vào file output
def writeBinFile(filename, list):
    with open(filename, 'w', encoding="utf-8") as file:
        for line in list:
            file.write(line + "\n")