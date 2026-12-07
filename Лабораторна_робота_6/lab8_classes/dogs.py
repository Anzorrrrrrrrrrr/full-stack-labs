"""Завдання 4. Клас Dog, породи-нащадки та клас Pets."""


class Dog:
    # атрибути класу
    mammal = True
    nature = "дружелюбна"
    breed = "дворняга"

    def __init__(self, name, age):
        self.name = name        # кличка
        self.age = age          # вік

    def description(self):
        return f"{self.name} — {self.age} р."

    def speak(self, sound="Гав!"):
        return f"{self.name} каже: {sound}"


class Labrador(Dog):
    nature = "лагідна"
    breed = "лабрадор"

    def swim(self):
        return f"{self.name} пливе за палицею"


class Bulldog(Dog):
    nature = "вперта"
    breed = "бульдог"

    def snore(self):
        return f"{self.name} гучно хропе"


class Husky(Dog):
    nature = "енергійна"
    breed = "хаскі"

    def howl(self):
        return f"{self.name} виє на місяць: Ауууу!"


class Pets:
    """Список домашніх улюбленців."""

    def __init__(self, animals):
        self.animals = list(animals)

    def walk(self):
        for dog in self.animals:
            print(dog.speak())

    def info(self):
        print(f"У мене {len(self.animals)} собаки.")
        for dog in self.animals:
            print(f"{dog.name} — {dog.age} р., порода: {dog.breed}, "
                  f"характер: {dog.nature}.")
        print("І всі вони ссавці, звісно." if all(d.mammal for d in self.animals) else "")


if __name__ == "__main__":
    pets = Pets([Labrador("Тоша", 6), Bulldog("Рекс", 3), Husky("Бім", 9)])
    pets.info()
    pets.walk()
    print(pets.animals[0].swim(), pets.animals[1].snore(), pets.animals[2].howl(), sep="\n")
