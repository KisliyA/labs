from abc import ABC, abstractmethod

# ==========================================
# 1. Интерфейс (Абстракция контракта)
# ==========================================
class Pet(ABC):
    @abstractmethod
    def express(self) -> None:
        pass

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_age(self) -> int:
        pass

    @abstractmethod
    def get_age_in_human_years(self) -> int:
        pass


# ==========================================
# 2. Абстрактный класс животного
# ==========================================
class Animal(Pet):
    def __init__(self, name: str, age: int):
        self._name = name
        self._age = age

    def happy_birthday(self):
        self._age += 1

    def get_name(self) -> str:
        return self._name

    def get_age(self) -> int:
        return self._age


# ==========================================
# 3. Конкретные реализации (Наследование)
# ==========================================
class Parrot(Animal):
    def get_age_in_human_years(self) -> int:
        return self.get_age() * 5

    def express(self) -> None:
        print(f'{self.get_name()}: "Hello!"')
        print(r"""   \
   (o>
\_//)
 \_/_)""")


class Turtle(Animal):
    def get_age_in_human_years(self) -> int:
        if self.get_age() <= 0:
            return 0
        return 15 + (self.get_age() - 1) * 2

    def express(self) -> None:
        print(r"""  _____     ____
 /      \  |  o |
|        |/ ___\|
|_________/
|_|_| |_|_|""")


# ==========================================
# 4. Класс Person (Владелец питомца)
# ==========================================
class Person:
    def __init__(self, name: str, pet: Pet = None):
        self._name = name
        self._pet = pet

    def set_pet(self, pet: Pet):
        self._pet = pet

    def get_pet_info(self):
        print("-" * 20)
        if self._pet is None:
            print(f"{self._name} has no pet yet")
            print("-" * 20)
            return

        print(f"Pet for {self._name} is named {self._pet.get_name()}")
        print(f"Age: {self._pet.get_age()} year(s), about {self._pet.get_age_in_human_years()} human years")
        print("And it expresses itself like this:")
        self._pet.express()
        print("-" * 20)


# ==========================================
# 5. Основная программа (строго по методичке)
# ==========================================
if __name__ == "__main__":
    # Создаем питомцев
    kesha = Parrot("Kesha", 2)
    zavala = Turtle("Zavala", 4)
    
    # Увеличиваем возраст Кеши (чтобы вывести 3 года)
    kesha.happy_birthday()

    # Создаем людей
    jack = Person("Jack", kesha)
    john = Person("John") # У Джона пока нет питомца

    # Вызываем метод для обоих
    jack.get_pet_info()
    john.get_pet_info()

    # Дарим Джону черепаху
    john.set_pet(zavala)
    john.get_pet_info()
