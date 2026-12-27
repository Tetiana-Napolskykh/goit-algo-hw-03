# Python Core – Homework 03

Practical Python assignments covering date and time operations, random number generation, input validation, and string processing using regular expressions.

---

## Assignments

### 01. Calculate Days Between Dates

**File:** `HW_3.1.py`

A Python program that calculates the number of days between a given date and the current date. It accepts a date in `YYYY-MM-DD` format, converts it into a date object, calculates the difference, and handles invalid date formats using exception handling.

#### Topics Covered

- **Date and Time:** `datetime` module, `datetime.strptime()`, `.date()`, and `.today()`.
- **Date Arithmetic:** date subtraction and `timedelta` objects.
- **String Formatting:** parsing dates using the `YYYY-MM-DD` format.
- **Exception Handling:** `try / except` and `ValueError`.
- **Functions:** defining functions, parameters, and return values.

#### Practical Skills

- Converting string representations of dates into date objects.
- Working with the current date.
- Calculating the difference between two dates in days.
- Handling invalid date formats without terminating the program.
- Returning positive or negative results depending on the date.

---

### 02. Generate Lottery Numbers

**File:** `HW_3.2.py`

A Python program that generates a set of unique random numbers for a lottery within a specified range. It validates input parameters, ensures that the requested quantity of numbers is available within the given range, and returns the generated numbers sorted in ascending order.

#### Topics Covered

- **Random Number Generation:** `random` module and `random.sample()`.
- **Sequences and Ranges:** `range()` and working with numerical intervals.
- **Data Validation:** checking input parameters and validating constraints.
- **Conditional Logic:** logical operators and compound conditions.
- **Lists:** storing, sorting, and returning collections of numbers.
- **Functions:** parameters, return values, and built-in methods.

#### Practical Skills

- Generating unique random numbers without repetition.
- Validating minimum and maximum range boundaries.
- Checking whether the requested quantity is valid.
- Using `random.sample()` to select unique elements.
- Sorting generated numbers in ascending order.
- Handling invalid input parameters by returning an empty list.

---

### 03. Normalize Phone Numbers

**File:** `HW_3.3.py`

A Python program that normalizes Ukrainian phone numbers into a standardized format suitable for SMS distribution. It removes unnecessary characters using regular expressions, keeps only digits, and adds the appropriate Ukrainian country code (`+38`).

#### Topics Covered

- **Regular Expressions:** `re` module and `re.sub()`.
- **String Processing:** removing unwanted characters and checking string prefixes.
- **Conditional Logic:** `if / elif / else` statements.
- **String Methods:** `.startswith()`.
- **List Processing:** list comprehensions and iteration.
- **Functions:** string parameters, processing, and return values.

#### Practical Skills

- Removing spaces, parentheses, hyphens, and other non-digit characters.
- Using regular expressions to filter phone number characters.
- Checking phone number prefixes.
- Adding the appropriate Ukrainian country code.
- Processing multiple phone numbers using list comprehensions.
- Preparing normalized phone numbers for SMS distribution.

---
