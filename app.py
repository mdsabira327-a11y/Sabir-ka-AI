print("👋 Namaste! Main Sabir ka AI hoon.")
while True:
    user = input("👉 Aap kya poochna chahte ho? ")
    if user.lower() in ["exit", "quit", "bye"]:
        print("😊 Alvida! Phir milenge.")
        break
    else:
        print("🤖 Aapne kaha:", user)
        print("👉 Mera jawab hai: Yeh future AI app hai!")
