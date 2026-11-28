# 1. import random
import random
from email import message

# 2. create Subjects

subjects=[
    "Nawaz Sharif",
    "Shahrukh Khan",
    "Nirmala sitharaman",
    "A Mumbhai Cat",
    "A Group Of Dogs",
    "A Group of Dogs",
    "Auto Rikshaw Driver",
    "Modi dog",
    "A confused pigeon",
    "An overly dramatic cat",
    "A rogue smart toaster",
    "A time-traveling grandma",
    "Florida Man",
    "An exhausted Wi-Fi router",
    "A secret society of raccoons",
    "A billionaire's pet goldfish",
    "A sleep-deprived programmer",
    "Three squirrels in a trench coat",
    "An AI that just discovered memes",
    "A suspiciously muscular duck"
]

Actions=[
    "launches",
    "cancel",
    "eat",
    "dances with",
    "declares war on ",
    "orders",
    "celebrates",
    "barking",
    "accidentally declares war on",
    "is caught aggressively arguing with",
    "starts a viral dance trend inside",
    "demands rent money from",
    "tries to pay with Monopoly money at",
    "launches a space program from",
    "gets banned for life from",
    "refuses to leave",
    "is elected supreme leader of",
    "challenges the manager to a duel at",
    "starts a pyramid scheme involving",
    "accidentally deletes the internet at"
]

Place_or_things=[

    "At Red Fort",
    "Lahore",
    "A plat of samosa",
    "England",
    "inside parliment",
    "During the ipl match",
    "At Sea ",
    "Driving licsense",
    "a 24-hour laundromat",
    "the International Space Station",
    "a local drive-thru",
    "a plate of cold biryani",
    "the neighborhood WhatsApp group",
    "a haunted IKEA",
    "the world's largest rubber duck",
    "a suspiciously quiet library",
    "an underground potato farm",
    "the backseat of a rickshaw",
    "a zoom meeting that could have been an email",
    "a broken ice cream machine"
]
# 3. start the headline generation loop

while  True:
    subject=random.choice(subjects)
    Action=random.choice(Actions)
    Place_or_thing=random.choice(Place_or_things)
    headline= f"BREAKING NEWS: {subject} {Action} {Place_or_thing}"
    print("\n " + headline)
    user_input=input("\n Do you want another headline? (Yes/No):   ".strip().lower())
    if user_input=="no":
        break

# print goodBye message
print("\n  Thanks for using the fake news Headline Generator.Have a fun Day" )

