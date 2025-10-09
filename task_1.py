''' Завдання 1
Створіть функцію get_days_from_today(date), яка розраховує кількість днів між заданою датою і поточною датою.'''

from datetime import datetime;

def get_days_from_today(date: str) -> int:
    try:
        given_date = datetime.strptime(date, '%Y-%m-%d').date()
        current_date = datetime.now().date()
        delta = current_date - given_date
        return delta.days
    except ValueError:
        return "Invalid date format. Please use the format 'YYYY-MM-DD'."

print(get_days_from_today('2024-10-09'))  
print(get_days_from_today('2026-10-09'))  
print(get_days_from_today('Hello'))  
print(get_days_from_today('12-12-2025'))  




