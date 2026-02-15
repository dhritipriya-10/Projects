import random

subjects = [
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai Cat",
    "A group of monkeys",
    "Prime Minister Modi",
    "Auto Rickshaw Driver from Delhi",
    "Mummy",
    "Papa",
    "Teddy",
    "Abhi",
    "Deepika",
    "Anushka",
    "Dhriti",
    "The Tree",
    "Buffy",
    "Fluffy",
    "Pandu"
    ]

actions = [
    "launches",
    "made history",
    "cancels",
    "dances with",
    "eats",
    "loves",
    "hates",
    "declares war on",
    "orders",
    "celebrates",
    "chatGPT",
    "drinks water",
    "throws food",
    "slaps",
    "claps",
    "does nagin dance",
    "hates sweet potato",
    "loves gossipping",
    ]

places_or_things = [
    "at Red Fort",
    "in Mumbai Local Train",
    "a plate of samosa",
    "inside parliament",
    "at Ganga Ghat",
    "during IPL match",
    "the audience",
    "in a wedding",
    "on the bench",
    "Maldives",
    "lived happily ever after",
    "phoenix mall",
    "in college",
    "happy journey"
    ]



#3. Start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing} "
    print("\n" + headline)

    user_input = input("\n Do you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

#Print goodbye message
print("\n Thanks for using the Fake News Headline Generator. Have a fun day.")
