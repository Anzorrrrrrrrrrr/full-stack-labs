"""Завдання 3. Класи Apple, AppleTree, Gardener."""


class Apple:
    states = ["Відсутнє", "Цвітіння", "Зелене", "Червоне"]

    def __init__(self, index):
        self._index = index
        self._state = Apple.states[0]

    def grow(self):
        i = Apple.states.index(self._state)
        if i < len(Apple.states) - 1:
            self._state = Apple.states[i + 1]

    def is_ripe(self):
        return self._state == Apple.states[-1]

    def __str__(self):
        return f"Яблуко №{self._index}: {self._state}"


class AppleTree:
    def __init__(self, count):
        self.apples = [Apple(i) for i in range(1, count + 1)]

    def grow_all(self):
        for apple in self.apples:
            apple.grow()

    def all_are_ripe(self):
        return all(apple.is_ripe() for apple in self.apples)

    def give_away_all(self):
        self.apples = []


class Gardener:
    def __init__(self, name, tree):
        self.name = name
        self._tree = tree

    def work(self):
        print(f"Садівник {self.name} працює...")
        self._tree.grow_all()

    def harvest(self):
        if self._tree.all_are_ripe():
            print(f"{self.name} зібрав(ла) урожай: {len(self._tree.apples)} яблук")
            self._tree.give_away_all()
            return True
        print("Попередження: яблука ще не дозріли!")
        return False

    @staticmethod
    def apple_base(apples):
        print(f"Кількість яблук: {len(apples)}")
        for a in apples:
            print(" ", a)


if __name__ == "__main__":
    single = [Apple(i) for i in range(1, 4)]
    single[0].grow()
    Gardener.apple_base(single)
    tree = AppleTree(5)
    gardener = Gardener("Марія", tree)
    gardener.work()
    gardener.harvest()
    while not gardener.harvest():
        gardener.work()
        Gardener.apple_base(tree.apples)
