from Matasano1 import *
from Matasano2 import binToHex
string = "1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736"
string = hexToByte(string)
acstring = ''
i=0
for j in range (0, 256,1):
    print(acstring)
    print(j)
    temp = 0
    acstring = ''
    for i in range (0,len(string), 1):
        temp = string[i] ^ j
        acstring += chr(temp)

#I found 88 works
acstring = ''

for i in range (0,len(string), 1):
        temp = string[i] ^ 88
        acstring += chr(temp)
print(acstring)
        
    