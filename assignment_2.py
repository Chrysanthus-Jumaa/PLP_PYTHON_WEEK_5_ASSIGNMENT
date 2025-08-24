class animal():
    def __init__(self,nutrition,movement,excrete):
        self.nutrition = nutrition
        self.movement = movement
        self.excrete = excrete

    def my_reproduction(self):
        raise NotImplementedError("Needs to be overriden by child classes.")

    def state_first_two_traits(self):
        return f"I carry out {self.nutrition} nutrition. I move by {self.movement}"

class mammal(animal):
    def my_reproduction(self):
        return f"I reproduce internally"

class fish(animal):
    def my_reproduction(self):
        return f"I reproduce externally"

fish1 = fish("heterotrophic","swimming","Faecal matter")

# print(fish1.state_first_two_traits())

dog1 = mammal("heterotrophic","walking","faecal matter")

print(fish1.my_reproduction())
print(dog1.my_reproduction())