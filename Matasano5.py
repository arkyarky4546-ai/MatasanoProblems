from Matasano1 import *
from Matasano2 import binToHex

message = """Burning 'em, if you ain't quick and nimble
I go crazy when I hear a cymbal"""
byte = []
ice = [ord('I'), ord('C'), ord('E')]
for i in range(0, len(message), 1):
    b = i%3
    byte.append(ord(message[i]) ^ ice[b])
byte = binToHex(byteToBits(byte))
print(byte)