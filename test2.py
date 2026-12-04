from tkinter import Tk

class Interface:
    from tkinter import Tk
    def __init__(self):
        self.root = Tk()

    def run(self):
        self.root.mainloop()


class Dog:
    name = "dogboy"
    def __init__(self, age):
        self.age = age

    def dossir(self):
        return f"je suis {self.name}"

chi = Dog(age=10)
chi.name = "israel"
print(chi.name)
print(chi.age)
print(chi.dossir())