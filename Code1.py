class Dog:
    def speak(self):
        return "woof"

class Cat:
    def speak(self):
        return "meow"

def animal_sound(self, animal):
    print(animal.speak())

animals = [Dog(), Cat()]
for a in animals:
    animal_sound(None, a)