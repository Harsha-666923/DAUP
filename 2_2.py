class Animal:
    def __init__(self,name):
        self.name = name

    def speak(self):
        print("This animal makes a sound.")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} says Woof!")

class cat(Animal):
    def speak(self):
        print(f"{self.name} says Meow!")

dog1 = Dog("Buddy")
cat1 = cat("Whiskers")

dog1.speak()
cat1.speak()