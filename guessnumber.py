import random

# Generate random number between 1 and 20
secret = random.randint(1, 20)

print("🎯 Welcome to the Guess the Number Game!")
print("I'm thinking of a number between 1 and 20...")

while True:
    try:
        guess = int(input("👉 Enter your guess (1–20): "))
    except ValueError:
        print("❌ Please enter a valid number!")
        continue

    if guess < 1 or guess > 20:
        print("⚠ Please guess within the range 1–20.")
        continue

    if guess == secret:
        print("🎉🎉Congratulations! You found it!! The number was", secret)
        break
    elif guess < secret:
        print("📉 Too low! Try again.")
    else:
        print("📈 Too high! Try again.")