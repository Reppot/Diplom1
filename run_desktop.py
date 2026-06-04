"""
Запуск приложения напрямую через Python (без Briefcase).
Используй этот файл для разработки и отладки на десктопе.

Установка зависимостей:
    pip install toga

Запуск:
    python run_desktop.py
"""
import sys
from pathlib import Path

# Добавляем src в PYTHONPATH
sys.path.insert(0, str(Path(__file__).parent / "src"))

from landgo.app import main

if __name__ == "__main__":
    app = main()
    app.main_loop()
