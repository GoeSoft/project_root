import json
from jsonschema import validate, ValidationError

schema = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "filename": {"type": "string"},
            "original_filename": {"type": "string"},
            "content": {"type": "string"},
            "size_bytes": {"type": "integer"},
            "modified": {"type": "string", "format": "date-time"}
        },
        "required": ["filename", "content", "size_bytes", "modified"]
    }
}

def validate_json():
    """Проверяет JSON по схеме."""
    try:
        with open("output/processed_data.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        validate(instance=data, schema=schema)
        print("✅ JSON валиден")
    except ValidationError as e:
        print(f"❌ Ошибка валидации: {e.message}")

if __name__ == "__main__":
    validate_json()