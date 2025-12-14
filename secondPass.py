from table import registers, opcode, funct, codeType

def int_to_bin_unsigned(value, bit_length):
   return format(value, "0" + str(bit_length) + "b") #Thêm 0 cho tới khi bằng bit_length

def int_to_bin_signed(value, bit_length):
    if (value < 0):
        value = value & ((1 << bit_length) - 1) #Tạo bù hai
    return format(value, "0" + str(bit_length) + "b")


def hex_to_int_signed(value, bit_length):
    value = int(value, 16)
    msb = value & (1 << (bit_length-1))
    if msb != 0:
        value = value - (1 << bit_length)
    return value

#Tạo lệnh loại R
def createRtype(opcode, rs, rt, rd, shamt, funct):
    machineCode = opcode + rs + rt + rd + shamt + funct
    return machineCode
#Tạo lệnh loại I
def createItype(opcode, rs, rt, imm):
    machineCode = opcode + rs + rt + imm
    return machineCode
#Tạo lệnh loại J
def createJtype(opcode, addr):
    machineCode = opcode + addr
    return machineCode

#Lấy opcode và operand
def getOpcodeOperand(codeLine):
    opcodeOperand = codeLine.split(maxsplit=1)
    return opcodeOperand

#Xác định định dạng lệnh
def getType(codeLine):
    temp = getOpcodeOperand(codeLine)
    return codeType[temp[0]]

#Xác định offset và base của dạng offset(base)
def offsetBase(operand):
    left = operand.find('(')
    right = operand.find(')')

    offset = operand[:left]
    base = operand[left+1:right]

    return offset, base 

#Lấy danh sách các toán hạng
def getOperandList(line):
    opcodeOperand = getOpcodeOperand(line)
    operand = opcodeOperand[1]
    temp = operand.split(',')
    operandList = []
    for x in temp:
        cleanString =x.strip()
        operandList.append(cleanString)
    return operandList


def CalculateImm(line, labelTable, currPC):
    opcodeOperand = getOpcodeOperand(line)
    op = opcodeOperand[0]
    operand = opcodeOperand[1]
    operand = operand.strip()
    operandList = getOperandList(line)
    
    instType = getType(line)
#Xử lý lệnh loại I
    if instType == "I":
        #xử lý lệnh dạng offset(base)
        if '(' in operand:
            offset = offsetBase(operandList[1])[0]
            if op.endswith("u"):
                if (offset.startswith("0x")):
                    offset = int(offset, 16)
                return int_to_bin_unsigned(int(offset), 16)
            if (offset.startswith("0x")):
                offset = hex_to_int_signed(offset, 16)
            return int_to_bin_signed(int(offset), 16)
        
        #Xử lý lệnh beq, bne
        elif op == "beq" or op == "bne":
            label = operandList[2]
            offset = (labelTable[label] - (currPC+4)) >> 2
            return int_to_bin_signed(int(offset), 16)
        
        #Xử lý các lệnh còn lại
        else:
            imm = operandList[len(operandList)-1]
            
            if op.endswith("u"):
                if imm.startswith("0x"):
                    imm = int(imm, 16)
                return int_to_bin_unsigned(int(imm), 16)
            
            if imm.startswith("0x"):
                imm = hex_to_int_signed(imm, 16)
            return int_to_bin_signed(int(imm), 16)
   
#Xử lý lệnh loại J
    if instType == "J":
        label = operandList[0]
        addr = labelTable[label] >> 2
        return int_to_bin_unsigned(int(addr), 26)
    
def GenerateBinary(codeList, labelTable):
    binaryList = []

    for lineIdx, codeLine in enumerate(codeList):
        op, operand = getOpcodeOperand(codeLine)
        operandList = getOperandList(codeLine)
        instType = getType(codeLine)
        pc = 4194304 + lineIdx * 4
        binaryCode = ""

        match instType:
        #Xử lý loại R
            case "R":
                funct_code = funct[op]
                shamt = "00000"

                if op == "jr":
                    rs = registers[operandList[0]]
                    rt = "00000"
                    rd = "00000"
                else:
                    rs = registers[operandList[1]]
                    rt = registers[operandList[2]]
                    rd = registers[operandList[0]]
                
                binaryCode = createRtype(opcode[op], rs, rt, rd, shamt, funct_code)
        #Xử lý loại I
            case "I":
                imm = CalculateImm(codeLine, labelTable, pc)
            #Xử lý các câu lệnh dạng offset(base)
                if "(" in operand:
                    rs = registers[offsetBase(operandList[1])[1]]
                    rt = registers[operandList[0]]
            #Xử lý lệnh beq
                elif op == "beq" or op == "bne":
                    rs = registers[operandList[0]]
                    rt = registers[operandList[1]]
            #Xử lý các lệnh load immediate
                elif op.startswith("l"):
                    rs = "00000"
                    rt = registers[operandList[0]]
            #Xử lý các lệnh còn lại
                else:
                    rs = registers[operandList[1]]
                    rt = registers[operandList[0]]
                binaryCode = createItype(opcode[op], rs, rt, imm)
            case "J":
                addr = CalculateImm(codeLine, labelTable, pc)
                binaryCode = createJtype(opcode[op], addr)
        #Đẩy mã máy vào list
        binaryList.append(binaryCode)
    
    return binaryList


            





                
                

