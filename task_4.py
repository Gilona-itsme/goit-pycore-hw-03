"Завдання 4"

"У межах вашої організації, ви відповідаєте за організацію привітань колег з днем народження. Щоб оптимізувати цей процес, вам потрібно створити функцію get_upcoming_birthdays, яка допоможе вам визначати, кого з колег потрібно привітати. Функція повинна повернути список всіх у кого день народження вперед на 7 днів включаючи поточний день."
"У вашому розпорядженні є список users, кожен елемент якого містить інформацію про ім'я користувача та його день народження. Оскільки дні народження колег можуть припадати на вихідні, ваша функція також повинна враховувати це та переносити дату привітання на наступний робочий день, якщо необхідно."

from datetime import datetime, timedelta

def get_upcoming_birthdays(users: list) -> list:
    today = datetime.now().date()
    birthday_format = "%Y.%m.%d"
    end_date = today + timedelta(days=7)
    upcoming_birthdays = []

    for user in users:
        birthday = datetime.strptime(user["birthday"], birthday_format).date()
        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year < today: # already celebrate
                birthday_this_year = birthday_this_year.replace(year=today.year + 1)
        if today <= birthday_this_year <= today + timedelta(days=7):
            if birthday_this_year.weekday() == 5:
                congratulation_date = birthday_this_year + timedelta(days=2)
            elif birthday_this_year.weekday() == 6:  
                congratulation_date = birthday_this_year + timedelta(days=1)
            else:
                congratulation_date = birthday_this_year
            upcoming_birthdays.append({
                'name': user['name'],
                'congratulation_date': congratulation_date.strftime('%Y.%m.%d')
            })       

          
    return upcoming_birthdays
       

users = [
    {"name": "John Doe", "birthday": "1985.11.23"},
    {"name": "Jane Smith", "birthday": "1990.10.07"},
    {"name": "Grace Lee", "birthday": "1990.10.12"},
    {"name": "Alice Johnson", "birthday": "1988.10.05"},
    {"name": "Bob Brown", "birthday": "1975.10.13"},


]
upcoming_birthdays2= get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays2)
