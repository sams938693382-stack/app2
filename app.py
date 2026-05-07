# 🤖 Oddiy AI Chat Bot (Python)
# Savol berasiz — bot javob qaytaradi

print("🤖 AI Bot ishga tushdi!")
print("Chiqish uchun: exit deb yozing.\n")

while True:
    user = input("Siz: ").lower()

    if user == "salom":
        print("Bot: Salom do‘stim 😎")

    elif user == "qalaysan":
        print("Bot: Zo‘rman, rahmat!")

    elif user == "isming nima":
        print("Bot: Men Python AI botman 🤖")

    elif user == "python":
        print("Bot: Python juda kuchli dasturlash tili 🔥")

    elif user == "it":
        print("Bot: IT — kelajak kasbi 💻")

    elif user == "kim yaratgan":
        print("Bot: Meni Xursandbek yaratdi 😎")

    elif user == "exit":
        print("Bot: Xayr 👋")
        break

    else:
        print("Bot: Bu savolni tushunmadim 😅")