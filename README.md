# Python Conditions & Loops Assessment

## 1. Project Title and Overview
**Python Conditions and Loops Assessment** is a collection of two console-based Python programs that practise conditional statements (`if`, `elif`, `else`) and loops (`for`, `range()`, counters and accumulators):

1. **Student Scholarship Eligibility System**
2. **Smart Pharmacy Inventory and Sales System**

## 2. Description of Both Programs

### Program 1 – `student_scholarship_system.py`
Checks if a student can receive a university scholarship.
- Asks for name, marks (%), attendance (%) and monthly family income.
- Validates input: name not empty, marks and attendance between 0 and 100, income not negative, and non-numeric input is rejected.
- Eligibility rules: marks >= 80%, attendance >= 85%, income <= Rs. 50,000.
- Eligible: marks >= 90% gives **Full Scholarship**, marks 80-89% gives **Partial Scholarship**.
- Not eligible: shows the exact reason(s) for every rule that failed.
- Prints a complete evaluation report.

### Program 2 – `pharmacy_inventory_system.py`
Processes the day's medicine sales for a pharmacy.
- Asks how many medicines to process, then uses a `for` loop over `range()`.
- For each medicine asks for name, stock, price per unit and quantity sold.
- Rejects a quantity sold greater than the available stock.
- Calculates sale amount (`quantity * price`) and remaining stock.
- Shows a **low-stock warning** if remaining stock is below 10.
- Keeps **total revenue** (accumulator) and **restock count** (counter).
- Prints a final report: medicines processed, total revenue, medicines needing restock.

## 3. Python Concepts Used
- Variables and constants
- `input()` and `print()` (f-strings, number formatting)
- Arithmetic operators (`+`, `-`, `*`, `+=`)
- Conditional statements: `if`, `elif`, `else`
- Comparison and logical checks
- `for` loop with `range()`
- `while` loop for re-asking after invalid input
- Counters and accumulators
- `try / except ValueError` for invalid input handling
- Functions (`def`), return values, lists
- `if __name__ == "__main__":`

## 4. How to Run
Requires Python 3.8 or newer.

```bash
git clone https://github.com/<your-username>/python-conditions-loops-assessment.git
cd python-conditions-loops-assessment

python student_scholarship_system.py
python pharmacy_inventory_system.py
```
(Use `python3` instead of `python` on Linux/macOS.)

## 5. Sample Input and Output

### Program 1
**Input**
```
Enter student name: Bilal
Enter marks (%): 70
Enter attendance (%): 60
Enter monthly family income (Rs.): 80000
```
**Output**
```
==================================================
      SCHOLARSHIP EVALUATION REPORT
==================================================
Student Name     : Bilal
Marks            : 70.0%
Attendance       : 60.0%
Monthly Income   : Rs. 80,000
--------------------------------------------------
Result           : Not Eligible
Reason(s):
  1. Marks (70.0%) are below the required 80%.
  2. Attendance (60.0%) is below the required 85%.
  3. Monthly family income (Rs. 80,000) is above the limit of Rs. 50,000.
==================================================
```

### Program 2
**Input**
```
How many medicines do you want to process? 3
Medicine 1: Panadol, stock 100, price 5.5, sold 20
Medicine 2: Amoxil, stock 15, price 120, sold 10
Medicine 3: Brufen, stock 20, price 30, sold 25 (rejected), then 12
```
**Output**
```
Medicine 2 of 3
  Sale amount     : Rs. 1,200.00
  Remaining stock : 5 units
  WARNING: Low stock for Amoxil! Restock needed.

Medicine 3 of 3
  Error: Only 20 units in stock. Enter a valid quantity.
  Sale amount     : Rs. 360.00
  Remaining stock : 8 units
  WARNING: Low stock for Brufen! Restock needed.

=============================================
        PHARMACY DAILY REPORT
=============================================
Medicines processed       : 3
Total revenue             : Rs. 1,670.00
Medicines needing restock : 2
Restock list              : Amoxil, Brufen
=============================================
```

## 6. Unit Cases and Test Cases with Results

### Program 1 – Scholarship System
| ID | Marks | Attendance | Income (Rs.) | Expected | Actual | Result |
|----|-------|-----------|--------------|----------|--------|--------|
| TC1 | 95 | 90 | 30,000 | Full Scholarship | Full Scholarship | PASS |
| TC2 | 90 (boundary) | 85 | 50,000 | Full Scholarship | Full Scholarship | PASS |
| TC3 | 85 | 90 | 20,000 | Partial Scholarship | Partial Scholarship | PASS |
| TC4 | 80 (boundary) | 85 | 50,000 | Partial Scholarship | Partial Scholarship | PASS |
| TC5 | 79.9 | 90 | 20,000 | Not Eligible (marks) | Not Eligible, 1 reason | PASS |
| TC6 | 90 | 84 | 20,000 | Not Eligible (attendance) | Not Eligible, 1 reason | PASS |
| TC7 | 90 | 90 | 50,001 | Not Eligible (income) | Not Eligible, 1 reason | PASS |
| TC8 | 50 | 50 | 90,000 | Not Eligible (3 reasons) | Not Eligible, 3 reasons | PASS |
| TC9 | empty name | - | - | Error, re-ask | "Name cannot be empty" | PASS |
| TC10 | "abc" for marks | - | - | Error, re-ask | "Please enter a valid number" | PASS |
| TC11 | marks 150 | - | - | Error, re-ask | "cannot be more than 100" | PASS |
| TC12 | income -100 | - | - | Error, re-ask | "cannot be less than 0" | PASS |

### Program 2 – Pharmacy System
| ID | Input | Expected | Actual | Result |
|----|-------|----------|--------|--------|
| TC1 | Stock 100, price 5.5, sold 20 | Sale Rs. 110, remaining 80, no warning | Same | PASS |
| TC2 | Stock 15, price 120, sold 10 | Sale Rs. 1,200, remaining 5, low-stock warning | Same | PASS |
| TC3 | Stock 20, sold 25 | Error, then accepts valid quantity | Same | PASS |
| TC4 | Stock 20, price 30, sold 12 | Sale Rs. 360, remaining 8, warning | Same | PASS |
| TC5 | 3 medicines above | Revenue Rs. 1,670, restock count 2 | Same | PASS |
| TC6 | Number of medicines "x" or 0 | Error, re-ask | Same | PASS |
| TC7 | Empty medicine name | Error, re-ask | Same | PASS |
| TC8 | Stock "abc" | Error, re-ask | Same | PASS |
| TC9 | Price -2 or 0 | Error, re-ask | Same | PASS |
| TC10 | Quantity sold = 0 | Sale Rs. 0, stock unchanged | Same | PASS |

All test cases passed.

## 7. Author Details
- **Name:** <Your Full Name>
- **Git UserName:** <your-github-username>
- **Email:** <your-email@example.com>
