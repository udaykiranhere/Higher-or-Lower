# imported from other files
import random
from art import logo,vs
from game_data import data

def data_format(account):
    # b=random.choice(data)
    name=account["name"]
    description=account["description"]
    country=account["country"]
    return f"a{name}, a {description}, from {country}"


def check_answer(user_guess, a_followers,b_followers):
    if a_followers > b_followers:
        return user_guess=="a"
    else:
        return user_guess=="b"

score=0
print(logo)

should_continue=True
b = random.choice(data)

# Make the game repeatable.
while should_continue:

    # Making account at position B become the next account at position A.
    a = b
    b = random.choice(data)

    if a == b:
        b = random.choice(data)

    print(f"Compare A: {data_format(a)}")
    print(vs)
    print(f"Against B: {data_format(b)} ")

    guess = input("Who has more followers? Type 'A' or 'B': ").lower()

#     clear the screen
    print("\n "*20)
    print(logo)

    #  Get follower count of each account

    a_follower_count=a["follower_count"]
    b_follower_count=b["follower_count"]

    # checks if user is correct
    correct_answer=check_answer(guess,a_follower_count,b_follower_count)

    # if user  got it right increment score by 1
    # keeps the score
    if correct_answer:
        score +=1
        print(f"You're right! Current score:{score}")
    else:
        print(f"you got it wrong, sorry try again! your's final score:{score}")
        should_continue=False















