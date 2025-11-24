import logging

logging.basicConfig(
    level=logging.ERROR,
    filename="task2.log",
    filemode="w",
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    x = 10 / 0
except Exception as e:
    logging.error(f"Помилка: {e}")
"""Завдання 2"""
