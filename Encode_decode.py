import random
def encode(value):

# splitting the value into high and low bytes
    high = value >> 8
    low = value & 0xFF
    return high, low
def decode(high, low):

    # combining both bytes again to get original value
    value = (high << 8) | low

    return value


# checking the functions using 10 random values
for i in range(10):

    #number between 0 and 4095
    original = random.randint(0, 4095)

    high, low = encode(original)

    decoded = decode(high, low)

    assert original == decoded

    # final result
    print(
        f"Original: {original} -> "
        f"High: {high}, Low: {low} -> "
        f"Decoded: {decoded} ✓"
    )