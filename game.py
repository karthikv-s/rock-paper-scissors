import random
print("Welcome to Rock Paper Scissors Game")

userpoint=0
computerpoint=0
choices=["rock","paper","scissors"]

while computerpoint<5 and userpoint<5:

    user_input=input("Enter your choice\nRock, Paper or Scissors:\n")
    user_input=user_input.lower()
    
    if user_input not in choices:
        print("Invalid input. Please enter Rock, Paper or Scissors.")
        continue

    random_choice=random.choice(choices)
    print(f"Computer choose: {random_choice}")

    if(user_input==random_choice):
        print("It's a tie")
        print(f"Computer Score-> {computerpoint} User Score-> {userpoint}")
        continue

    elif(user_input,random_choice) in[
        ("rock","scissors"),
        ("paper","rock"),
        ("scissors","paper")
    ]:
        print("User Scores")
        userpoint+=1
        
        print(f"Computer Score-> {computerpoint} User Score-> {userpoint}")
        continue
    else:
        print("Computer Scores")
        computerpoint+=1
        
        print(f"Computer Score-> {computerpoint} User Score-> {userpoint}")
        continue


if computerpoint==5 or userpoint==5:
    if computerpoint==5:
        print(f"Computer wins the game with {computerpoint} points against {userpoint} points")
    else:
        print(f"User wins the game with {userpoint} points against {computerpoint} points")

