import os
from pathlib import Path

def create_structure():
    """Создаёт структуру директорий."""
    dirs = [
        "data/raw",
        "data/processed",
        "logs",
        "backups",
        "output"
    ]
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)
        print(f"✅ Создана папка: {d}")

if __name__ == "__main__":
    create_structure()