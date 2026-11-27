def easyEncrypt(letter, shift):
    new_strs = []

    for character in letter:
        c = (ord(character)+shift)
        new_strs.append(chr(c))
    return ''.join(new_strs)

def easyDecrypt(letter,shift):
    new_str = []

    for character in letter:
        c = (ord(character)-shift)
        new_str.append(chr(c))
    return ''.join(new_str)

letter = input("Enter a sentence to encrypt:")
shift = int(input('How many shifts: '))

enMsg = easyEncrypt(letter, shift)
print(f'Original message:  {letter}.')
print(f'Encrypted message: {enMsg}.')
deMsg = easyDecrypt(enMsg, shift)
print(f'Decrypted message: {deMsg}.')
