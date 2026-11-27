def binary_to_decimal(binary_str):
    if not binary_str or binary_str[0] == '0':
        raise ValueError("Invalid input: The binary string must not be empty and should not start with '0'")

    decimal = 0
    power = len(binary_str) - 1

    for digit in binary_str:
        if digit not in ('0', '1'):
            raise ValueError("Invalid input: The binary string must contain only '0' or '1'")
        
        decimal += int(digit) * (2 ** power)
        power -= 1

    return decimal

binary_str = "101010"
try:
    decimal_result = binary_to_decimal(binary_str)
    print(f"The decimal representation of {binary_str} is: {decimal_result}")
except ValueError as e:
    print(e)
