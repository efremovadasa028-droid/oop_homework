class Cat:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def meow(self):
        return f"Мяу! Меня зовут {self.name}"

    def happy_birthday(self):
        self.age += 1
        return f"Барсик празднует день рождения — ему {self.age}!"

cat = Cat("Барсик", 3)
print(cat.meow())
print(cat.happy_birthday())
print(cat.age)