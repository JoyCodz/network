def xor(a, b):
    result = ""

    for i in range(1, len(b)):
        if a[i] == b[i]:
            result += "0"
        else:
            result += "1"

    return result


def mod2div(dividend, divisor):

    pick = len(divisor)

    temp = dividend[0:pick]

    while pick < len(dividend):

        if temp[0] == "1":
            temp = xor(divisor, temp) + dividend[pick]
        else:
            temp = xor("0" * pick, temp) + dividend[pick]

        pick += 1

    if temp[0] == "1":
        temp = xor(divisor, temp)
    else:
        temp = xor("0" * pick, temp)

    return temp


# Sender

data = input("Enter Data Bits: ")
generator = input("Enter Generator: ")

appended_data = data + "0" * (len(generator) - 1)

remainder = mod2div(appended_data, generator)

codeword = data + remainder

print("\nCRC Bits :", remainder)
print("Codeword :", codeword)

# Receiver

print("\n----- Receiver Side -----")

received = input("Enter Received Codeword: ")

check = mod2div(received, generator)

if "1" in check:
    print("Error Detected!")
else:
    print("No Error Detected.")