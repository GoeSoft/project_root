import os
from datetime import datetime

def create_files():
    """Создаёт файлы в data/raw с разными кодировками."""
    raw_dir = "data/raw"
    os.makedirs(raw_dir, exist_ok=True)

    files = [
        ("file1_utf8.txt", "Привет, мир! Hello, world!", "utf-8"),
        ("file2_latin1.txt", "Café naïve résumé", "latin1"),
    ]

    for filename, content, encoding in files:
        path = os.path.join(raw_dir, filename)
        with open(path, "w", encoding=encoding) as f:
            f.write(content)
        print(f"📄 Создан файл: {path} (кодировка: {encoding})")

    # Логируем
    with open("logs/process.log", "a", encoding="utf-8") as log:
        log.write(f"[{datetime.now()}] Файлы созданы.\n")

if __name__ == "__main__":
    create_files()