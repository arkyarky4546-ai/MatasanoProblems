
def hexToByte(hex):
    result = []
    for i in range(0, len(hex), 2):
        pair1 = hex[i]
        pair2 = hex[i+1]
        byteValue = 16 * int(pair1 , 16) + int(pair2 , 16)
        result.append(byteValue)
    return result


def byteToBits(byte):
    result = ''
    for i in byte:
        result += bin(i)[2:].zfill(8)
    return result

def binTo64(bin):
    result = []
    string = ''
    base64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    for i in range(0, len(bin), 6):
        current = bin[i] + bin[i+1] + bin[i+2] + bin[i+3] + bin[i+4] + bin[i+5]
        number = int(current, 2)
        result.append(base64[number])
    for i in range(0, len(result), 1):
        string += result[i]
    return string
acString = "49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d"
#print(binTo64(byteToBits(hexToByte(acString))))
