class Animal:
    def make_sound(self):
        print("Sme animals make sounds")
    
class dog(Animal):
    def male_sound(self):
        print("Dog says bow bow")

class cat(Animal):
    def make_sound(self):
        print("Cat says meow meow")

class bird(Animal):
    def make_sound(self):
        print("Bird says chirp chirp")

animals = [dog() ,cat(), bird()]

for animal in animals:
    animal.make_sound()