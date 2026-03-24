score = 0

questions = [
    {"q": "2 + 2?", "a": "4"},
    {"q": "Capital of India?", "a": "Delhi"},
    {"q": "10 / 2?", "a": "5"}
]

print("Quiz Started 🚀")

for i in questions:
    ans = input(i["q"] + " : ")

    if ans.lower() == i["a"].lower():
        print("Correct ✅")
        score += 1
    else:
        print("Wrong ❌ | Correct answer:", i["a"])

print("\nFinal Score:", score)