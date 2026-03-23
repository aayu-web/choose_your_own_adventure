import random

def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)
    return roll

value = roll()
print(value)

while True:
    player = input("Enter the number of players (1-4): ")
    
    if player.isdigit():
        players = int(player)
        if 2 <= players <= 4:
            break
        else:
            print("Players must be between 2 and 4")
    else:
        print("Invalid input. Please try again")

print(players)
max_score = 50
player_scores=[0 for _ in range(players)]

print(player_scores)
while max(player_scores)< max_score:
    for player_inx in range(player):
        
    should_roll = input("Do you want to roll?(y)")
    if should_roll.lower() !="y":
        break
    value = roll()
    if value == 0 :
        print("you rolled a 1!Turn done!")
        break
    else:
        current_score += value
        print("you rolled a ", value)
        print("your score is:", current_score)
