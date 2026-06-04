import random 
def get_choice():
    player_choice = input("enter a choice (rock,paper,scissor): ")
    options = ["rock","paper","scissor"]
    computer_choice = random.choice(options)
    choices = {"player":player_choice , "computer":computer_choice}
    return choices 
def check_win(player,computer):
    print(f"you choose {player}, and computer choose {computer}")
    if player == computer:
        return "its a tie "
    elif player == "rock":
      if computer == "scissors":
        return "rock smashes scissors and you win "
      else :
         return "paper covers rock and you lose"
    elif player == "scissors":
      if computer == "paper":
        return " scissors cuts paper and you win "
      else :
         return "rock smashes scissors and you lose"
    elif player == "paper":
      if computer == "rock":
        return " paper covers rock and you win "
      else :
         return "scissors cuts paper and you lose"
choices = get_choice()

result = check_win(choices["player"],choices["computer"])
print(result)
