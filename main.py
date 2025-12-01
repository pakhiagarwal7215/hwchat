print("Hello there User🙋🏽‍♀️! I am Chatbot what is your name?")
name = input()
print(f"Nice to meet you,{name}😊✨")
while True:
    print("How are you feeling today? (good/bad/okay)")
    mood = input().lower()
    if mood == "good":
        print("That's lovely to hear .Would you like to share what makes you happy?")
    elif mood == "bad":
        print("Oh.. maybe I can help you feel better , you can start by telling me what made you sad")
    elif mood == "okay":
        print("You seem a bit bored maybe coding python can add a little spark in your day!")
    else:
        print("I see. it's sometimes hard to put your feelings into words")
    print("What is one thing you like to do in your free time?")
    hobby = input()
    print(f"That's a very fun hobby {name} .{hobby}is a great thing to do while you are bored.")
    print(f"Would you like to keep talking {name}?")
    choice = input().lower()
    if choice == "exit":
        print(f"It was nice chatting with you, {name}. Goodbye!")
        break