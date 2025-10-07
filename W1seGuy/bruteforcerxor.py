import string

def findFirstFour(fourhex):
    decInputDecimal = list(bytes.fromhex(fourhex))
    firstfourknown = "THM{"
    xored = ""
    for i in range(0,4):
        xored += chr(decInputDecimal[i] ^ ord(firstfourknown[i]))
    return xored

def decryptor(hexoutput, key):
    plaintext = ""
    hexintodecnums = list(bytes.fromhex(hexoutput))
    for i in range(0,len(hexoutput)//2):
        plaintext += chr(hexintodecnums[i] ^ ord(key[i % len(key)]))
    print(plaintext)
    return plaintext

def wgbrute(hexoutput, fourkeychars):
    ascii_chars = string.ascii_letters + string.digits
    print("\nBruteforce started:")
    for char in ascii_chars:
        tempkey = fourkeychars + char
        keydecryptedtext = decryptor(hexoutput, tempkey)
        if keydecryptedtext[-1] == "}":
            return tempkey

if __name__ == '__main__':
    print("TryHackMe WiseGuy ctf!!")
    hextext = input("Enter the encrypted hex output: ")
    firstfourkeychars = findFirstFour(hextext[0:8])
    print("First four key characters used to encrypt the known characters \"THM{\" are:")
    print(firstfourkeychars)

    finalKey = wgbrute(hextext,firstfourkeychars)
    print("\nFinal key for the wiseguy ctf:")
    print(finalKey)