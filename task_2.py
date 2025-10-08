"Завдання 2"
"Вам необхідно написати функцію get_numbers_ticket(min, max, quantity), яка допоможе генерувати набір унікальних випадкових чисел для таких лотерей. Вона буде повертати випадковий набір чисел у межах заданих параметрів, причому всі випадкові числа в наборі повинні бути унікальні."
import random

def get_numbers_ticket(min_num: int, max_num: int, quantity: int) -> list:
    if not all(isinstance(x, int) for x in [min_num, max_num, quantity]):
        return [], "Oopps! All parameters must be integers."
    if min_num < 1 or max_num > 1000 or min_num >= max_num or quantity < 1 or quantity > (max_num - min_num + 1):
        return [], "Oopps! Parameters are out of valid range."
  
    unique_numbers = set()
    
    while len(unique_numbers) < quantity:
        unique_numbers.add(random.randint(min_num, max_num))
    
    return sorted(list(unique_numbers))


lottery_numbers = get_numbers_ticket(1, 49, 6)
#print("Ваші лотерейні числа:", lottery_numbers)
#print(get_numbers_ticket(1, 10, 5))
#print(get_numbers_ticket(1, 10, 0))
#print(get_numbers_ticket(10, 1, 5))
#print(get_numbers_ticket(1, 10, -5))
#print(get_numbers_ticket(1, 6, 10))
#print(get_numbers_ticket("111", "10", "5"))
#print(get_numbers_ticket(1, True, None))
