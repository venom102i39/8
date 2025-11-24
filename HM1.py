import logging
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    filename="task1.log",
    filemode="w",
    format="%(asctime)s - %(levelname)s - %(message)s"
)

date_today = datetime.now().strftime("%Y-%m-%d")
logging.info(f"Сьогоднішня дата: {date_today}")
"""Завдання 1"""