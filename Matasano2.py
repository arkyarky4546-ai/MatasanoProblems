from Matasano1 import *
string = "1c0111001f010100061a024b53535009181c"
maskString = "686974207468652062756c6c277320657965"
binaryString = byteToBits(hexToByte(string))
binaryMaskString = byteToBits(hexToByte(maskString))
bitMask = int(binaryMaskString, 2) ^ int(binaryString, 2)
bitMask = bin(bitMask)[2:].zfill(4-len(bin(bitMask)[2:])%4+len(bin(bitMask)[2:]))


def binToHex(bin):
    result = []
    string = ''
    hex = "0123456789abcdef"
    for i in range(0, len(bin), 4):
        current = bin[i] + bin[i+1] + bin[i+2] + bin[i+3]
        number = int(current, 2)
        result.append(hex[number])
    for i in range(0, len(result), 1):
        string += result[i]
    return string
print(binToHex(bitMask))
