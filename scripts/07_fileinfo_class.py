import os
import json
from dataclasses import dataclass, asdict
from datetime import datetime

@dataclass
class FileInfo:
    filename: str
    full_path: str
    size: int
    created: str
    modified: str

def collect_file_info():
    """Собирает информацию о файлах из processed."""
    proc_dir = "data/processed"
    files_info = []

    for filename in os.listdir(proc_dir):
        path = os.path.join(proc_dir, filename)
        stat = os.stat(path)
        info = FileInfo(
            filename=filename,
            full_path=path,
            size=stat.st_size,
            created=datetime.fromtimestamp(stat.st_ctime).isoformat(),
            modified=datetime.fromtimestamp(stat.st_mtime).isoformat()
        )
        files_info.append(asdict(info))

    # Сериализация
    with open("output/fileinfo.json", "w", encoding="utf-8") as f:
        json.dump(files_info, f, ensure_ascii=False, indent=2)

    # Десериализация
    with open("output/fileinfo.json", "r", encoding="utf-8") as f:
        loaded = json.load(f)
        print(f"✅ Загружено {len(loaded)} объектов FileInfo")

if __name__ == "__main__":
    collect_file_info()