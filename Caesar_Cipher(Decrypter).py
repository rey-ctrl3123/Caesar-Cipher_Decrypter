alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".lower()
result = ""

word = input("Enter the Message You Want To Decrypt:- ").lower()
shift = int(input("Enter the Shift You Want To Decrypt to:- "))

for char in word:
    position = alphabet.find(char) - shift
    position = position%26
    new = alphabet[position]
    result = result + new

print(result)

