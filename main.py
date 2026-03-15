from random import randint
print("Let's play rock paper scissors!")
draws = 0
wins = 0
losses = 0
def draw():
    global draws
    draws += 1
def won():
    global wins
    wins += 1
def lost():
    global losses
    losses += 1
while True:
    plays = draws + wins + losses
    if plays > 100:
        print("Dude, stop.")
    randc = randint(1, 3)
    choice = str(input("1. Rock\n2. Paper\n3. Scissors\n>>>"))
    if choice == "1":
        if randc == 1:
            draw()
            print(f"I pick rock. Draw - {draws}")
        elif randc == 2:
            lost()
            print(f"I pick paper. You lost - {losses}")
        elif randc == 3:
            won()
            print(f"I pick scissors. You won - {wins}")
    elif choice == "2":
        if randc == 1:
            won()
            print(f"I pick rock. You won - {wins}")
        elif randc == 2:
            draw()
            print(f"I pick paper. Draw - {draws}")
        elif randc == 3:
            lost()
            print(f"I pick scissors. You lost - {losses}")
    elif choice == "3":
        if randc == 1:
            lost()
            print(f"I pick rock. You lost - {losses}")
        elif randc == 2:
            won()
            print(f"I pick paper. You won - {wins}")
        elif randc == 3:
            draw()
            print(f"I pick scissors. Draw - {draws}")
    else:
        print("Are you stupid? Let's try again")