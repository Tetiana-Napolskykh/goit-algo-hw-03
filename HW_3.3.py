"""
Create a function normalize_phone(phone_number) 
that normalizes phone numbers to a standard format, 
keeping only digits and the '+' symbol at the beginning.
"""
import re

def normalize_phone(phone_number):
    phone_number = re.sub(r'[^\d+]', '', phone_number)

    if phone_number.startswith('+380'):
        return phone_number
    
    elif phone_number.startswith('380'):
        return '+' + phone_number
    
    else:
        return '+38' + phone_number

    
numbers = [
    "067123 4567",
    "(095) 234-5678",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   "]

sanitized_numbers = [normalize_phone(num) for num in numbers]
print("Normalized phone numbers for SMS distribution:", sanitized_numbers)