# Данные 4 этапов. Каждый этап: 4 действия, у каждого 3 исхода.


def outcome(text, code=0, hp=0, speed=0, energy=0, hire=None):
    # Удобный словарь исхода. effects хранит только дополнительные изменения.
    return {
        "text": text,
        "effects": {"code": code, "hp": hp, "speed": speed, "energy": energy},
        "hire": hire,
    }


STAGES = [
    {
        "id": 1,
        "name": "Командная строка",
        "version": "v0.1",
        "avatar": "[>_ ]",
        "actions": {
            "Исследовать": [
                outcome("ls", code=1),
                outcome("cd .."),
                outcome("rm -rf", hp=-10),
            ],
            "Отдохнуть": [
                outcome("кофе", energy=2),
                outcome("спящий режим", hp=5),
                outcome("залип в соцсетях", energy=-1),
            ],
            "Читать документацию": [
                outcome("man ls", code=2),
                outcome("чтение на английском", code=1),
                outcome("совет со Stack Overflow", speed=1),
            ],
            "Позвать на помощь": [
                outcome("Вася-Стажёр", hire="Вася-Стажёр"),
                outcome("Админ Борис", hire="Админ Борис"),
                outcome("Гена-Линуксоид", hire="Гена-Линуксоид"),
            ],
        },
    },
    {
        "id": 2,
        "name": "Лес папок",
        "version": "v0.5",
        "avatar": "[>_<]",
        "actions": {
            "Исследовать": [
                outcome("find . -name '*.py'", code=1),
                outcome("ls -la", code=1),
                outcome("symlink-петля в неверной папке", hp=-5),
            ],
            "Отдохнуть": [
                outcome("перерыв у костра", energy=2),
                outcome("спать под деревом", hp=5),
                outcome("потерялся в лесу", energy=-1),
            ],
            "Читать документацию": [
                outcome("man find", code=2),
                outcome("README.md", code=1),
                outcome("alias", speed=1),
            ],
            "Позвать на помощь": [
                outcome("Лена-Тестировщица", hire="Лена-Тестировщица"),
                outcome("Маша-Фронтенд", hire="Маша-Фронтенд"),
                outcome("Олег-Бэкендер", hire="Олег-Бэкендер"),
            ],
        },
    },
    {
        "id": 3,
        "name": "Река потоков (stdin/stdout)",
        "version": "v0.9",
        "avatar": "[^_^]",
        "actions": {
            "Исследовать": [
                outcome("кусок кода в stdout", code=3, speed=1),
                outcome("wc -c", code=1),
                outcome("tail -f завис в потоке", energy=-1),
            ],
            "Отдохнуть": [
                outcome("курортный отдых", energy=2),
                outcome("очистить буфер", hp=5),
                outcome("залип в соцсетях вниз по реке", energy=-1),
            ],
            "Читать документацию": [
                outcome("man read", code=2),
                outcome("man write", code=1),
                outcome("man tty", speed=1),
            ],
            "Позвать на помощь": [
                outcome("Дима-DevOps", hire="Дима-DevOps"),
                outcome("Аня-Аналитик", hire="Аня-Аналитик"),
                outcome("спам-бот", energy=-1),
            ],
        },
    },
    {
        "id": 4,
        "name": "Серверная (босс)",
        "version": "v1.0",
        "avatar": "[$_$]",
        "actions": {
            "Исследовать": [
                outcome("резервный конфиг найден", code=1),
                outcome("journalctl -xe подсказал фикс", code=2),
                outcome("принудительный reboot", hp=-5),
            ],
            "Отдохнуть": [
                outcome("технический перерыв", energy=2),
                outcome("перезагрузка сервиса", hp=5),
                outcome("ночное дежурство запутало", energy=-1),
            ],
            "Читать документацию": [
                outcome("man systemd", code=2),
                outcome("man nginx", code=1),
                outcome("man sync", speed=1),
            ],
            "Позвать на помощь": [
                outcome("Сеньор Пётр", hire="Сеньор Пётр"),
                outcome("Тимлид Ирина", hire="Тимлид Ирина"),
                outcome("все на созвоне"),
            ],
        },
    },
]