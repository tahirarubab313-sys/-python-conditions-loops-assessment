"""
Task 1: Student Scholarship Eligibility System
Topic : Conditional statements (if, elif, else)

The program asks for a student's name, marks (%), attendance (%) and monthly
family income, validates the input, checks eligibility and prints a report.
"""

# ---------- Eligibility rules (constants) ----------
MIN_MARKS = 80          # minimum marks % required
MIN_ATTENDANCE = 85     # minimum attendance % required
MAX_INCOME = 50000      # maximum monthly family income (Rs.)
FULL_SCHOLARSHIP_MARKS = 90  # marks % for a Full Scholarship


def read_name():
    """Keep asking until the name is not empty."""
    while True:
        name = input("Enter student name: ").strip()
        if name == "":
            print("  Error: Name cannot be empty. Please try again.")
        else:
            return name


def read_number(prompt, minimum, maximum=None):
    """Read a number and make sure it is inside the allowed range."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  Error: Please enter a valid number (letters/empty not allowed).")
            continue

        if value < minimum:
            print(f"  Error: Value cannot be less than {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  Error: Value cannot be more than {maximum}.")
        else:
            return value


def main():
    print("=" * 50)
    print("   STUDENT SCHOLARSHIP ELIGIBILITY SYSTEM")
    print("=" * 50)

    # ---------- Input with validation ----------
    name = read_name()
    marks = read_number("Enter marks (%) [0-100]: ", 0, 100)
    attendance = read_number("Enter attendance (%) [0-100]: ", 0, 100)
    income = read_number("Enter monthly family income (Rs.): ", 0)

    # ---------- Eligibility check: collect every failed rule ----------
    reasons = []
    if marks < MIN_MARKS:
        reasons.append(f"Marks are {marks:.2f}% (minimum required is {MIN_MARKS}%)")
    if attendance < MIN_ATTENDANCE:
        reasons.append(f"Attendance is {attendance:.2f}% (minimum required is {MIN_ATTENDANCE}%)")
    if income > MAX_INCOME:
        reasons.append(f"Monthly family income is Rs. {income:,.0f} (maximum allowed is Rs. {MAX_INCOME:,})")

    # ---------- Decide the result ----------
    if len(reasons) == 0:
        status = "ELIGIBLE"
        if marks >= FULL_SCHOLARSHIP_MARKS:      # 90% and above
            scholarship = "Full Scholarship"
        elif marks >= MIN_MARKS:                 # 80% - 89%
            scholarship = "Partial Scholarship"
        else:                                    # safety branch (cannot happen)
            scholarship = "None"
    else:
        status = "NOT ELIGIBLE"
        scholarship = "None"

    # ---------- Report ----------
    print("\n" + "=" * 50)
    print("        SCHOLARSHIP EVALUATION REPORT")
    print("=" * 50)
    print(f"Student Name          : {name}")
    print(f"Marks                 : {marks:.2f}%")
    print(f"Attendance            : {attendance:.2f}%")
    print(f"Monthly Family Income : Rs. {income:,.0f}")
    print("-" * 50)
    print(f"Eligibility Status    : {status}")
    print(f"Scholarship Awarded   : {scholarship}")
    if status == "NOT ELIGIBLE":
        print("Reason(s):")
        for number, reason in enumerate(reasons, start=1):
            print(f"  {number}. {reason}")
    print("=" * 50)


if __name__ == "__main__":
    main()
