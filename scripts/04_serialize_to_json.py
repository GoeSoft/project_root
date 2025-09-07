import os
import json
from datetime import datetime

def serialize_to_json():
    """Собирает данные из processed и сохраняет в JSON."""
    proc_dir = "data/processed"
    output_file = "output/processed_data.json"
    data = []

    for filename in os.listdir(proc_dir):
        path = os.path.join(proc_dir, filename)
        stat = os.stat(path)
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()

        data.append({
            "filename": filename,
            "original_filename": filename.replace("_processed", ""),
            "content": content,
            "size_bytes": stat.st_size,
            "modified": datetime.fromtimestamp(stat.st_mtime).isoformat()
        })

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"💾 JSON сохранён: {output_file}")

if __name__ == "__main__":
    serialize_to_json()