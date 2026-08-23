# Бухгалтерия

Учебный проект — структура программы «Бухгалтерия».

## Структура проекта

```
accounting/
├── main.py                    # точка входа
├── requirements.txt
├── application/
│   ├── __init__.py
│   ├── salary.py                # calculate_salary()
│   └── db/
│       ├── __init__.py
│       └── people.py            # get_employees()
```

## Запуск

```bash
python main.py
```

Выведет текущую дату и время, затем вызовет `get_employees()` из
`application/db/people.py` и `calculate_salary()` из `application/salary.py`.

## Пакет из requirements.txt

В `requirements.txt` указан пакет [`rich`](https://pypi.org/project/rich/)
(версия 15.0.0) — библиотека для красивого вывода в терминал.
