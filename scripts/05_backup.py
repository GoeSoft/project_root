import os
import shutil
import datetime

def create_backup():
    """Создаёт ZIP-архив data/ в backups/"""
    now = datetime.datetime.now().strftime("%Y%m%d")
    backup_name = f"backup_{now}.zip"
    backup_path = os.path.join("backups", backup_name)

    shutil.make_archive(backup_path.replace(".zip", ""), 'zip', "data")
    print(f"📦 Резервная копия: {backup_path}")

if __name__ == "__main__":
    create_backup()