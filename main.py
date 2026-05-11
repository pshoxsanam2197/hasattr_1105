# 4-m
class Animal:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def make_sound(self, sound):
        print(f"Sound: {sound}")

class Toy:
    def play(self):
        print("Oddiy method")

class Zo:
    def test_sound(self, animal, sound):
        if hasattr(animal, "sound"):
            animal.sound()
        else:
            print("sound method topilmadi.")

a1 = Animal("Cat", "Black")
t1 = Toy()

zo = Zo()
zo.test_sound(a1, "miav")
a1.make_sound("miav")
zo.test_sound(a1, "miav")
