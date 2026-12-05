from parrot import Parrot
from turtle import Turtle
from person import Person

if __name__ == "__main__":
    # Создаем питомцев
    kesha = Parrot("Kesha", 2)
    zavala = Turtle("Zavala", 4)
    
    # Увеличиваем возраст Кеши
    kesha.happy_birthday()

    # Создаем людей
    jack = Person("Jack", kesha)
    john = Person("John") # У Джона пока нет питомца

    # Вызываем метод
    jack.get_pet_info()
    john.get_pet_info()

    # Дарим Джону черепаху
    john.set_pet(zavala)
    john.get_pet_info()