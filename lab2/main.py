from abc import ABC, abstractmethod

# ==========================================
# 1. Абстракция контракта (Интерфейс)
# ==========================================
class Pet(ABC):
    """Интерфейс для всех питомцев (аналог интерфейса в Java)."""
    
    @abstractmethod
    def express(self) -> None:
        """Издавать звук / показывать себя"""
        pass

    @abstractmethod
    def get_name(self) -> str:
        """Возвращать кличку"""
        pass

    @abstractmethod
    def get_age(self) -> int:
        """Возвращать обычный возраст"""
        pass

    @abstractmethod
    def get_age_in_human_years(self) -> int:
        """Возвращать возраст в человеческих годах"""
        pass


# ==========================================
# 2. Абстрактный класс животного
# ==========================================
class Animal(Pet):
    """Базовый класс, хранящий общее состояние всех питомцев."""
    
    def __init__(self, name: str, age: int):
        # Инкапсуляция: делаем поля "защищенными" (нижнее подчеркивание)
        self._name = name
        self._age = age

    def happy_birthday(self):
        """Увеличивает возраст на 1."""
        self._age += 1

    def get_name(self) -> str:
        return self._name

    def get_age(self) -> int:
        return self._age


# ==========================================
# 3. Конкретные реализации (Наследование и Полиморфизм)
# ==========================================
class Parrot(Animal):
    def get_age_in_human_years(self) -> int:
        # Каждый год попугая равен 5 человеческим
        return self.get_age() * 5

    def express(self) -> None:
        print(f'{self.get_name()}: "Hello!"')
        print(r"""   \
   (o>
\_//)
 \_/_)""")


class Turtle(Animal):
    def get_age_in_human_years(self) -> int:
        # За первый год 15 человеческих лет, за каждый последующий - по 2
        if self.get_age() <= 0:
            return 0
        return 15 + (self.get_age() - 1) * 2

    def express(self) -> None:
        print(r"""  _____     ____
 /      \  |  o |
|        |/ ___\|
|_________/
|_|_| |_|_|""")


class Cat(Animal):
    # Добавлено специально для демонстрации принципа OCP 
    # (мы добавили новый класс, но класс Person трогать не пришлось)
    def get_age_in_human_years(self) -> int:
        return self.get_age() * 7

    def express(self) -> None:
        print(f'{self.get_name()}: "Meow!"')
        print(r""" /\_/\
( o.o )
 > ^ <""")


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
        
        # Если питомца нет
        if self._pet is None:
            print(f"{self._name} has no pet yet")
            print("-" * 20)
            return

        # Полиморфизм: мы не знаем, кто именно (Turtle, Parrot или Cat), 
        # мы просто вызываем методы интерфейса Pet
        print(f"Pet for {self._name} is named {self._pet.get_name()}")
        print(f"Age: {self._pet.get_age()} year(s), about {self._pet.get_age_in_human_years()} human years")
        print("And it expresses itself like this:")
        self._pet.express()
        print("-" * 20)


# ==========================================
# 5. Основная программа
# ==========================================
if __name__ == "__main__":
    # 1. Создаем питомцев
    kesha = Parrot("Kesha", 2)
    zavala = Turtle("Zavala", 4)
    murzik = Cat("Murzik", 3)

    # Кеша прожил еще один год (проверка инкапсуляции)
    kesha.happy_birthday() 

    # 2. Создаем людей и привязываем питомцев
    jack = Person("Jack", kesha)
    john = Person("John") # У Джона пока нет питомца

    # 3. Вызываем метод для обоих
    jack.get_pet_info()
    john.get_pet_info()

    # 4. Дарим Джону черепаху
    john.set_pet(zavala)
    john.get_pet_info()
    
    # 5. Демонстрируем OCP (Джек меняет питомца на кота)
    print("\n--- Проверка расширяемости (Джек завел кота) ---")
    jack.set_pet(murzik)
    jack.get_pet_info()