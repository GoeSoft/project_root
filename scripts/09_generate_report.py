import json
from datetime import datetime

report = {
    "timestamp": datetime.now().isoformat(),
    "tasks": [
        {
            "name": "Создание структуры",
            "status": "Выполнено",
            "time_minutes": 5
        },
        {
            "name": "Запись файлов",
            "status": "Выполнено",
            "time_minutes": 10
        },
        {
            "name": "Обработка файлов",
            "status": "Выполнено",
            "time_minutes": 15
        },
        {
            "name": "Сериализация",
            "status": "Выполнено",
            "time_minutes": 10
        },
        {
            "name": "Резервное копирование",
            "status": "Выполнено",
            "time_minutes": 5
        },
        {
            "name": "Восстановление",
            "status": "Выполнено",
            "time_minutes": 5
        },
        {
            "name": "Класс FileInfo",
            "status": "Выполнено",
            "time_minutes": 10
        },
        {
            "name": "Валидация JSON",
            "status": "Выполнено",
            "time_minutes": 10
        }
    ],
    "conclusions": [
        "Успешно использован chardet для определения кодировки",
        "JSON Schema обеспечил контроль целостности данных",
        "Возможны улучшения: асинхронная обработка, GUI"
    ],
    "difficulties": [
        "Работа с кодировками требует внимания",
        "Валидация JSON требует точного описания схемы"
    ]
}

with open("output/report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

print("📝 Отчёт сохранён: output/report.json")