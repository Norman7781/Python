def easyEncrypt(letter, shift, direction="r"):
    new_strs = []

    for character in letter:
        if character.isalpha():
            if direction == "r":
                base = ord('a') if character.islower() else ord('A')
                c = (ord(character) - base + shift) % 26
            elif direction == "l":
                base = ord('a') if character.islower() else ord('A')
                c = (ord(character) - base - shift) % 26
            else:
                raise ValueError("Invalid direction. Use 'r' for right or 'l' for left.")

            new_strs.append(chr(c + base))
        else:
            new_strs.append(character)

    return ''.join(new_strs)

def easyDecrypt(letter, shift, direction="r"):
    if direction == "r":
        return easyEncrypt(letter, shift, direction="l")
    elif direction == "l":
        return easyEncrypt(letter, shift, direction="r")
    else:
        raise ValueError("Invalid direction. Use 'r' for right or 'l' for left.")

letter = input('Enter a sentence to encrypt/decrypt: ')
shift = int(input('How many shifts: '))
direction = input('Shift direction (Type "r" for right or "l" for left): ')

enMsg = easyEncrypt(letter, shift, direction)
print(f'Original message:  {letter}.')
print(f'Encrypted/Decrypted message: {enMsg}.')
