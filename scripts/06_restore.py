import shutil
import os

def restore_backup():
    """Находит последний бэкап и восстанавливает data/"""
    backups = [f for f in os.listdir("backups") if f.startswith("backup_") and f.endswith(".zip")]
    if not backups:
        print("❌ Нет бэкапов для восстановления")
        return

    latest = max(backups)
    backup_path = os.path.join("backups", latest)
    shutil.unpack_archive(backup_path, "data_restored", 'zip')
    print(f"🔁 Восстановлено из: {backup_path}")

if __name__ == "__main__":
    restore_backup()