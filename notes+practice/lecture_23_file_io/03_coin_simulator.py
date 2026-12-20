class Coin:
    def __init__(self):
        self.side_up = "Heads"
    
    def toss(self):
        if random.randint(0, 1) == 0:
            self.side_up = "Heads"
        else:
            self.side_up = "Tails"

    def get_side_up(self):
        return self.side_up

print(f"Initial side up: {Coin().get_side_up()}")