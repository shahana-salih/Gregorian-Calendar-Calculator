def is_leap_year(year):
    """Check if a year is a leap year"""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def is_valid_date(date, month, year):
    """Validate the entered date"""
    if month < 1 or month > 12 or date < 1:
        return False

    days_in_month = [
        31,
        29 if is_leap_year(year) else 28,
        31, 30, 31, 30,
        31, 31, 30, 31, 30, 31
    ]

    return date <= days_in_month[month - 1]


def calculate_day(date, month, year):
    """Calculate day using modular arithmetic (Zeller’s Congruence)"""

    original_year = year

    if month == 1:
        month = 13
        year -= 1
    elif month == 2:
        month = 14
        year -= 1

    K = year % 100
    J = year // 100

    h = (date + (13 * (month + 1)) // 5 +
         K + (K // 4) +
         (J // 4) + (5 * J)) % 7

    weekdays = [
        "Saturday", "Sunday", "Monday",
        "Tuesday", "Wednesday", "Thursday", "Friday"
    ]

    return weekdays[h]


# ================= MAIN PROGRAM =================

print("=== Modular Arithmetic Based Calendar Calculator ===")

while True:
    try:
        date = int(input("\nEnter Date (1-31): "))
        month = int(input("Enter Month (1-12): "))
        year = int(input("Enter Year: "))

        if not is_valid_date(date, month, year):
            print("Invalid date entered. Please try again.")
            continue

        weekday = calculate_day(date, month, year)

        print("\nResult:")
        print(f"{date}/{month}/{year} falls on {weekday}")

        if is_leap_year(year):
            print("Leap Year: Yes")
        else:
            print("Leap Year: No")

    except ValueError:
        print("Please enter valid numeric values.")
        continue

    while True:
        choice = input("\nDo you want to check another date? (y/n): ").lower()
        if choice == 'y':
            break
        elif choice == 'n':
            print("Thank you for using the Calendar Calculator!")
            exit()
        else:
            print("Please enter 'y' or 'n' only.")
