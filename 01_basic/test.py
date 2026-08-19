class chai:
    def __init__(self, sweetness, milk_level):
        self.sweetness = sweetness
        self.milk_level = milk_level

    def sip(self):
        print("Sipping chai with sweetness level")

    def add_sugar(self, amount):
        print("Added sugar")


my_chai = chai(sweetness=5, milk_level=3)

my_chai.add_sugar(2)