import random
n = random.randint(1, 100)
guess = 0
total_guess = 10
max_num = 100
print("Guess the number - between 1 and 100")

while guess < total_guess:
    guess +=1
    ask = int(input(f"Attempt {guess}/{total_guess} - Enter your guess: "))
    if ask>n:
        print("Lower number please")
    elif ask <n:
     print("higher number please")
    elif ask < 1 or ask > max_num:
        print("⚠️ You entered a number out of range! Try between 1 and 100.")
        continue
    else:   
       print(f"You Guessed the number {ask} correctly in {guess} attempts!")
       break
else:
   print("All attempts are over, try again later")

     
   


