#step-1 import random

import random 

#step-2 subjects
subjects = input("Enter subjects (comma separated): ").split(",")
actions = input("Enter actions (comma separated): ").split(",")
places_or_things = input("Enter places/things (comma separated): ").split(",")
"""subjects=[
    "Salman khan",
    "Dhoni",
    "Virat kholi",
    "RitiK Roshan",
    "Nirmala Sitharaman",
    "A Mumbbai Cat",
    "A Gourp of Monkey",
    "Prime Minister",
    "Auto Rickshhaw Driver from Delhi"
]
Action=[
    "launches",
    "cancels",
    "dances with",
    "eats",
    "orders",
    "celebrates"
]

places_or_thing=[
    "at red fort",
    "in mumbai",
    "inside parliament",
    "at ganga ghat",
    "during ipl match",
    "at india gate",
    "at delhi"
    ]"""


# Cleaning spaces
subjects = [s.strip() for s in subjects]
actions = [a.strip() for a in actions]
places_or_things = [p.strip() for p in places_or_things]


# start loop  headline generation loop 
while True:
    subject = str(random.choice(subjects))
    action = str(random.choice(actions))
    place = str(random.choice(places_or_things))

    headline = f"BREAKING NEWS: {subject} {actions} {place}"
    print("\n", headline)

    # append to file instead of overwrite
    with open("news.txt", "a") as f:
        f.write(headline + "\n")

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break

print("\nThanks for using Fake News Headline Generator!")