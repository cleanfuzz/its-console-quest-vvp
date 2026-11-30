# Данные разрабов и создание игрока. Без классов: только словари и функции.


def create_player():
    # Словарь с состоянием Консолика.
    return {
        "hp": 20,
        "hp_max": 30,
        "code": 0,
        "speed": 1,
        "energy": 5,
        "team": [],  # имена нанятых разрабов
    }


# 10 разрабов. bonus увеличивает атаку, остальные поля — дополнительные эффекты найма.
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
    # Ищем разраба по имени
    for dev in DEVS:
        if dev["name"] == dev_name:
            return dev
    return None