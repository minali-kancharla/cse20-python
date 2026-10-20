import random

# Coin flip simulation
coin_flip = random.choice(["Heads", "Tails"])
print(f"Coin Flip Result: {coin_flip}")

# Die roll simulation
die_roll = random.randint(1, 6)
print(f"Die Roll Result: {die_roll}")

# Simulate 50 die rolls and count sixes
six_count = 0
for _ in range(50):
    if random.randint(1, 6) == 6:
        six_count += 1
print(f"Out of 50 die rolls, rolled a 6 total of {six_count} times.")