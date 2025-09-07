import os
import chardet
from pathlib import Path

def swap_case(text):
    """Меняет регистр букв: a → A, A → a"""
    return ''.join(c.lower() if c.isupper() else c.upper() if c.islower() else c for c in text)

def process_files():
    """Читает файлы из raw, определяет кодировку, меняет регистр, сохраняет в processed."""
    raw_dir = "data/raw"
    proc_dir = "data/processed"
    Path(proc_dir).mkdir(exist_ok=True)

    for filename in os.listdir(raw_dir):
        raw_path = os.path.join(raw_dir, filename)
        proc_path = os.path.join(proc_dir, f"{Path(filename).stem}_processed.txt")

        # Определяем кодировку
        with open(raw_path, 'rb') as f:
            raw_data = f.read()
            encoding = chardet.detect(raw_data)['encoding']

        with open(raw_path, 'r', encoding=encoding) as f:
            content = f.read()

        processed = swap_case(content)

        with open(proc_path, 'w', encoding='utf-8') as f:
            f.write(processed)

        print(f"🔄 Обработано: {filename} (кодировка: {encoding}) → {proc_path}")

if __name__ == "__main__":
    process_files()