from readwriteasm import *
from firstPass import *
from secondPass import *
codeList = readASMFile("input.txt")
#Xoá comment, tạo label_tabel và danh sách ko có label
label_table = {}
listWithoutLabel = []

firstPass(codeList, label_table, listWithoutLabel)
machineCodeList = GenerateBinary(listWithoutLabel, label_table)
writeBinFile("output.bin", machineCodeList)



