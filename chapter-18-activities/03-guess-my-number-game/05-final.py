import random;

print("Guess my number (0-100)");
answer = round(random.random() * 100);

playing = True;

while playing:
    guess = input("Enter your guess? (or 'quit' to stop)");
    if guess == "quit":
        playing = False;
        continue;
    
    guess = int(guess);

    if guess == answer:
        print("Well done, you guess correctly");
        playing = False;
        continue;
    elif guess < answer:
        print("Your guess was too low");
    else:
        print("Your guess was too high");