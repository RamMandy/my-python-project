number = 9
guess_count = 0

while guess_count < 3:
    guess_number = input("GUESS: ")
    guess_count += 1
    if int(guess_number) == number:
       print("You are win")
       break
else:
    print("You are lost")
