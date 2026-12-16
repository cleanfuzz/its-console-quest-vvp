# Данные игрока и разрабов.

from config import START_HP, START_HP_MAX, START_CODE, START_SPEED, START_ENERGY


def create_player():
    # При новом запуске создаём Консолика с начальными характеристиками.
    return {
        "hp": START_HP,
        "hp_max": START_HP_MAX,
        "code": START_CODE,
        "speed": START_SPEED,
        "energy": START_ENERGY,
        "team": [],
    }


DEVS = [
    {"name": "Вася-Стажёр", "stage": 1, "bonus": 1, "hp": 0, "speed": 0, "energy": 0},
    {"name": "Админ Борис", "stage": 1, "bonus": 0, "hp": 5, "speed": 0, "energy": 0},
    {"name": "Гена-Линуксоид", "stage": 1, "bonus": 0, "hp": 0, "speed": 1, "energy": 0},

    {"name": "Лена-Тестировщица", "stage": 2, "bonus": 2, "hp": 0, "speed": 1, "energy": 0},
    {"name": "Маша-Фронтенд", "stage": 2, "bonus": 1, "hp": 0, "speed": 0, "energy": 1},
    {"name": "Олег-Бэкендер", "stage": 2, "bonus": 2, "hp": 0, "speed": 0, "energy": -1},

    {"name": "Дима-DevOps", "stage": 3, "bonus": 0, "hp": 0, "speed": 2, "energy": 0},
    {"name": "Аня-Аналитик", "stage": 3, "bonus": 1, "hp": 5, "speed": 0, "energy": 0},

    {"name": "Сеньор Пётр", "stage": 4, "bonus": 3, "hp": 0, "speed": 0, "energy": 0},
    {"name": "Тимлид Ирина", "stage": 4, "bonus": 2, "hp": 5, "speed": 0, "energy": 0},
]


def find_dev_by_name(dev_name):
    # Ищем разраба по имени.
    for dev in DEVS:
        if dev["name"] == dev_name:
            return dev

    return None
