"""
Главный модуль программы «Бухгалтерия».
"""

import datetime

from application.salary import calculate_salary
from application.db.people import get_employees


if __name__ == '__main__':
    now = datetime.datetime.now()
    print(f'Текущая дата и время запуска: {now.strftime("%d.%m.%Y %H:%M:%S")}')
    print('-' * 50)

    get_employees()
    print('-' * 50)

    calculate_salary()
