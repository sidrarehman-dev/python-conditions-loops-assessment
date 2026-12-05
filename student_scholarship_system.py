"""
Student Scholarship Eligibility System
Topic: Conditional statements (if, elif, else)

Checks whether a student qualifies for a university scholarship
based on marks, attendance and monthly family income.
"""

# Eligibility rules (kept as constants so they are easy to change)
MIN_MARKS = 80
MIN_ATTENDANCE = 85
MAX_INCOME = 50000
FULL_SCHOLARSHIP_MARKS = 90


def get_name():
    """Keep asking until the name is not empty."""
    while True:
        name = input("Enter student name: ").strip()
        if name == "":
            print("  Error: Name cannot be empty.")
        else:
            return name


def get_number(prompt, minimum, maximum=None):
    """Ask for a number and re-ask until it is valid.
    minimum is required; maximum is optional."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  Error: Please enter a valid number.")
            continue

        if value < minimum:
            print(f"  Error: Value cannot be less than {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  Error: Value cannot be more than {maximum}.")
        else:
            return value


def evaluate_scholarship(marks, attendance, income):
    """Return (status, reasons).
    status  -> 'Full Scholarship', 'Partial Scholarship' or 'Not Eligible'
    reasons -> list of reasons (only filled when not eligible)."""
    reasons = []

    if marks < MIN_MARKS:
        reasons.append(f"Marks ({marks}%) are below the required {MIN_MARKS}%.")
    if attendance < MIN_ATTENDANCE:
        reasons.append(f"Attendance ({attendance}%) is below the required {MIN_ATTENDANCE}%.")
    if income > MAX_INCOME:
        reasons.append(f"Monthly family income (Rs. {income:,.0f}) is above the limit of Rs. {MAX_INCOME:,}.")

    # Not eligible if at least one rule failed
    if len(reasons) > 0:
        return "Not Eligible", reasons

    # Eligible: decide the type of scholarship
    if marks >= FULL_SCHOLARSHIP_MARKS:
        return "Full Scholarship", reasons
    elif marks >= MIN_MARKS:
        return "Partial Scholarship", reasons
    else:
        return "Not Eligible", reasons  # safety net, never reached


def print_report(name, marks, attendance, income, status, reasons):
    """Print the complete evaluation report."""
    print("\n" + "=" * 50)
    print("      SCHOLARSHIP EVALUATION REPORT")
    print("=" * 50)
    print(f"Student Name     : {name}")
    print(f"Marks            : {marks}%")
    print(f"Attendance       : {attendance}%")
    print(f"Monthly Income   : Rs. {income:,.0f}")
    print("-" * 50)
    print(f"Result           : {status}")
    if status == "Not Eligible":
        print("Reason(s):")
        for number, reason in enumerate(reasons, start=1):
            print(f"  {number}. {reason}")
    else:
        print("Congratulations! You meet all the eligibility rules.")
    print("=" * 50)


def main():
    print("--- Student Scholarship Eligibility System ---")
    name = get_name()
    marks = get_number("Enter marks (%): ", 0, 100)
    attendance = get_number("Enter attendance (%): ", 0, 100)
    income = get_number("Enter monthly family income (Rs.): ", 0)

    status, reasons = evaluate_scholarship(marks, attendance, income)
    print_report(name, marks, attendance, income, status, reasons)


if __name__ == "__main__":
    main()
