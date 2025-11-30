
phone_number = input("Enter phone number : ")

numbers ={
    "1" :  "one",
    "2": "two",
    "3" : "three"
}

output = ""
for number in phone_number:
    output +=numbers.get(number, "!") + " "
print(output)

print(numbers["1"])
