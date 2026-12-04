# Python Conditions and Loops Assessment

## 1. Project Title and Overview
**Python Conditions and Loops Assessment** is a set of two console programs that practise
conditional statements (`if`, `elif`, `else`) and loops (`for`, `range()`) with
input validation, counters and accumulators.

## 2. Description of Both Programs

### Task 1: Student Scholarship Eligibility System (`student_scholarship_system.py`)
Asks for the student's name, marks (%), attendance (%) and monthly family income, validates them
(name not empty, marks and attendance between 0 and 100, income not negative) and checks eligibility:

| Rule | Requirement |
|------|-------------|
| Marks | at least 80% |
| Attendance | at least 85% |
| Monthly family income | Rs. 50,000 or less |

If eligible: marks 90% or above gives a **Full Scholarship**, marks 80-89% gives a **Partial Scholarship**.
If not eligible, every failed rule is shown as an exact reason. A full evaluation report is printed.

### Task 2: Smart Pharmacy Inventory and Sales System (`pharmacy_inventory_system.py`)
Asks how many medicines to process, then uses a `for` loop to read each medicine's name, stock,
price per unit and quantity sold. It checks that the quantity sold does not exceed the stock,
calculates the sale amount and remaining stock, shows a **low-stock warning** if remaining stock is below 10,
adds each sale to a **total revenue accumulator** and counts medicines needing restock.
The final report shows medicines processed, total revenue and medicines needing restock.

## 3. Python Concepts Used
- Variables, constants and data types (`str`, `int`, `float`, `list`)
- `input()` and `print()` with f-string formatting
- Arithmetic operators (`*`, `-`, `+=`)
- Conditional statements: `if`, `elif`, `else`
- Comparison and logical checks
- `for` loop with `range()`
- `while True` loops for re-asking invalid input
- Counter and accumulator variables
- `try` / `except ValueError` for invalid values
- Functions for reusable validation, `if __name__ == "__main__"`

## 4. How to Run
Python 3.8 or newer is required.
```bash
python student_scholarship_system.py
python pharmacy_inventory_system.py
```

## 5. Sample Input and Output

### Task 1
```text
Enter student name: Ayesha Khan
Enter marks (%) [0-100]: 92
Enter attendance (%) [0-100]: 95
Enter monthly family income (Rs.): 40000

==================================================
        SCHOLARSHIP EVALUATION REPORT
==================================================
Student Name          : Ayesha Khan
Marks                 : 92.00%
Attendance            : 95.00%
Monthly Family Income : Rs. 40,000
--------------------------------------------------
Eligibility Status    : ELIGIBLE
Scholarship Awarded   : Full Scholarship
==================================================
```

### Task 2
```text
How many medicines do you want to process? 3

--- Medicine 1 of 3 ---
Medicine name: Panadol
Current stock (units): 100
Price per unit (Rs.): 5.5
Quantity sold: 40
Sale amount     : Rs. 220.00
Remaining stock : 60

--- Medicine 2 of 3 ---
Medicine name: Amoxil
Current stock (units): 30
Price per unit (Rs.): 45
Quantity sold: 25
Sale amount     : Rs. 1,125.00
Remaining stock : 5
WARNING: Low stock for Amoxil! Only 5 left.

--- Medicine 3 of 3 ---
Medicine name: Brufen
Current stock (units): 20
Price per unit (Rs.): 12
Quantity sold: 8
Sale amount     : Rs. 96.00
Remaining stock : 12

=======================================================
            FINAL DAILY REPORT
=======================================================
Medicines processed         : 3
Total revenue               : Rs. 1,441.00
Medicines needing restock   : 1
Restock list                : Amoxil
=======================================================
```

## 6. Unit Cases and Test Cases with Test Results

### Task 1: Scholarship System
| # | Input (name, marks, attendance, income) | Expected | Actual | Result |
|---|------------------------------------------|----------|--------|--------|
| 1 | Ayesha Khan, 92, 95, 40000 | Eligible, Full Scholarship | Eligible, Full Scholarship | Pass |
| 2 | Bilal Ahmed, 84.5, 88, 50000 | Eligible, Partial (income boundary) | Eligible, Partial Scholarship | Pass |
| 3 | Sara Ali, 70, 60, 80000 | Not eligible, 3 reasons | Not eligible, marks + attendance + income reasons | Pass |
| 4 | Hina, 95, 80, 20000 | Not eligible, attendance reason only | Not eligible, 1 reason (attendance) | Pass |
| 5 | Empty name, then "Usman" | Error, asks again | "Name cannot be empty", then accepted | Pass |
| 6 | Marks `abc` / `105`, then 85 | Error for each, then accepted | Both rejected, 85 accepted | Pass |
| 7 | Attendance `-5`, then 90 | Error, then accepted | "cannot be less than 0", then accepted | Pass |
| 8 | Income `-100`, then 30000 | Error, then accepted | Rejected, then accepted | Pass |

### Task 2: Pharmacy System
| # | Input | Expected | Actual | Result |
|---|-------|----------|--------|--------|
| 1 | 3 medicines (Panadol 100/5.5/40, Amoxil 30/45/25, Brufen 20/12/8) | Revenue 1441.00, 1 restock | Revenue Rs. 1,441.00, 1 restock (Amoxil) | Pass |
| 2 | Medicines count `0`, then `x`, then 2 | Errors, then accepted | Both rejected, 2 accepted | Pass |
| 3 | Empty medicine name | Error, asks again | "This field cannot be empty" | Pass |
| 4 | Negative stock `-5` | Error, asks again | "Value must be at least 0" | Pass |
| 5 | Price `0` | Error, asks again | "Price must be greater than 0" | Pass |
| 6 | Stock 10, quantity sold 20 | Error, asks again | "Only 10 units in stock" | Pass |
| 7 | Stock 10, sold 5 | Remaining 5, low-stock warning | Warning shown, counted for restock | Pass |
| 8 | Stock 50, sold 50 | Remaining 0, warning | Remaining 0, warning shown | Pass |

## 7. Author Details
- **Name:** Tahira Rubab
- **Git UserName:** tahirarubab313-sys
- **Email:** tahirarubab313@gmail.com
