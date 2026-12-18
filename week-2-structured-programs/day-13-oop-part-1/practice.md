# Day 13: Practice

## Instructions

- Type every line yourself rather than copying it; typing is how the syntax becomes familiar.
- Work on each exercise for at least 20 minutes before opening a hint.
- You get hints, not full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 13 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py` (on macOS, `python3 ex1.py` if the course environment is not active).
- Check every class you write against the checklist at the end of Section 9 of the lesson.

---

## Level 1: Fundamentals

### Exercise 1: Your first class

Write a class `Book`. Its `__init__` stores three instance attributes: `title`, `author` and `pages`. Create two books named `book_1` and `book_2`. Print one line for each, reading the attributes with a dot (`book_1.title`).

Expected output:

```
The Silent River by Meera Nair, 312 pages
Code and Coffee by Arjun Rao, 198 pages
```

<details><summary>Hint</summary>

`__init__` takes `self` and then three parameters. Store each one on the instance, for example `self.title = title`; a value left only in the parameter is discarded when `__init__` returns.
</details>

---

### Exercise 2: Readable and debuggable output

Add `__str__` and `__repr__` to the `Book` class from Exercise 1. Then run these three lines after creating the two books:

```python
print(book_1)
print(repr(book_1))
print([book_1, book_2])
```

Expected output:

```
The Silent River by Meera Nair (312 pages)
Book('The Silent River', 'Meera Nair', 312)
[Book('The Silent River', 'Meera Nair', 312), Book('Code and Coffee', 'Arjun Rao', 198)]
```

<details><summary>Hint 1</summary>

Both methods must **return** a string. A special method that prints instead of returning causes a `TypeError`.
</details>

<details><summary>Hint 2</summary>

To get quotes around the title and author, use `!r` inside the f-string: `{self.title!r}`.
</details>

---

### Exercise 3: Rectangle

Write a class `Rectangle` with `width` and `height` attributes and three methods: `area()`, `perimeter()` and `is_square()`. If either value is zero or negative, `__init__` must raise `ValueError("Width and height must be positive")`.

Create a 4 x 6 rectangle and a 5 x 5 rectangle, and print a line for each. Then, inside `try`/`except`, try to create a rectangle with width `-2` and print the error.

Expected output:

```
Rectangle 4 x 6: area 24, perimeter 20, square: False
Rectangle 5 x 5: area 25, perimeter 20, square: True
Error: Width and height must be positive
```

<details><summary>Hint</summary>

`is_square()` can return the comparison itself, which already evaluates to `True` or `False`. No `if` statement is needed.
</details>

---

## Level 2: Application

### Exercise 4: Step tracker

Fitness apps record step counts against a daily goal. Write a class `StepTracker`:

- `__init__(self, owner, daily_goal=10000)` stores the owner, the goal and a step count that starts at 0
- `add_steps(steps)` adds to the count; it raises `ValueError` if `steps` is zero or negative
- `progress()` returns the percentage of the goal reached, rounded to 1 decimal place
- `goal_reached()` returns `True` or `False`

Create a tracker with the default goal. Add three walks of 3500, 4200 and 2900 steps, and print the progress after each one.

Expected output:

```
After walk 1: 3,500 steps (35.0% of goal)
After walk 2: 7,700 steps (77.0% of goal)
After walk 3: 10,600 steps (106.0% of goal)
Goal reached: True
```

<details><summary>Hint 1</summary>

Store the walks in a list and loop over it with `enumerate(walks, start=1)` to get the walk number.
</details>

<details><summary>Hint 2</summary>

`:,` adds commas between thousands: `f"{7700:,}"` gives `7,700`.
</details>

---

### Exercise 5: Student report

Write a class `Student` that stores a name and a dictionary of marks. The dictionary starts empty and is created in `__init__`. Add these methods:

- `add_mark(subject, mark)`: stores the mark; raises `ValueError(f"Mark must be between 0 and 100, got {mark}")` if the mark is below 0 or above 100
- `average()`: returns the average of all marks
- `best_subject()`: returns the subject with the highest mark
- `__str__()`: returns the name, a colon, then each subject and mark, separated by commas (see the first line below)

Create a student named Riya and add Maths 92, Physics 78 and English 85. Print the student, the average and the best subject. Then, inside `try`/`except`, try to add 105 for Chemistry and print the error.

Expected output:

```
Riya: Maths 92, Physics 78, English 85
Average: 85.0
Best subject: Maths
Error: Mark must be between 0 and 100, got 105
```

<details><summary>Hint 1</summary>

`max(self.marks, key=self.marks.get)` returns the key with the largest value. You used this on Day 6.
</details>

<details><summary>Hint 2</summary>

For `__str__`, build a list of strings such as `"Maths 92"` with a list comprehension over `self.marks.items()`, then join it with `", ".join(...)`.
</details>

---

### Exercise 6: Support tickets

A customer support system assigns every ticket a unique, sequential ID. Write a class `Ticket`:

- Class attributes: `PREFIX = "TKT"` and a counter `issued = 0`
- `__init__(self, customer, issue)` increases the counter and builds an ID such as `TKT-0001`; every new ticket has `status = "open"`
- `close()` sets the status to `"closed"`
- `__str__()` returns `ID | customer | issue`

Create the three tickets below and print each one. Close the second ticket. Print the number of tickets issued (from the class attribute). Then print the IDs of the open tickets, collected with a list comprehension.

Expected output:

```
TKT-0001 | Riya | Login page not loading
TKT-0002 | Arjun | Payment failed twice
TKT-0003 | Meera | Cannot reset password
Tickets issued: 3
Open tickets: ['TKT-0001', 'TKT-0003']
```

<details><summary>Hint 1</summary>

Update the counter through the class name, `Ticket.issued += 1`, not through `self`. Section 5 of the lesson explains why.
</details>

<details><summary>Hint 2</summary>

`:04d` pads a whole number with zeros to four digits: `f"{7:04d}"` gives `0007`.
</details>

---

## Level 3: Challenge

### Exercise 7: Fix the wallet

This code has **five** bugs. Some raise exceptions and some produce wrong results silently. Type it as shown, run it, and fix one bug at a time. For each bug, add a comment like `# BUG: ... | FIX: ...`. When fixed, `__str__` must return text such as `Riya: Rs. 550`.

```python
class Wallet:
    transactions = []

    def __init__(self, owner, balance=0):
        owner = owner
        self.balance = balance

    def add_money(amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount
        self.transactions.append(("add", amount))

    def pay(self, amount):
        self.balance -= amount
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.transactions.append(("pay", amount))

    def __str__(self):
        return self.balance


riya_wallet = Wallet("Riya", 500)
arjun_wallet = Wallet("Arjun")
riya_wallet.add_money(200)
arjun_wallet.add_money(100)
riya_wallet.pay(150)
print(riya_wallet)
print(riya_wallet.owner, riya_wallet.transactions)
print(arjun_wallet.owner, arjun_wallet.transactions)

try:
    arjun_wallet.pay(1000)
except ValueError as error:
    print("Rejected:", error)
print(arjun_wallet)
```

Expected output after all fixes:

```
Riya: Rs. 550
Riya [('add', 200), ('pay', 150)]
Arjun [('add', 100)]
Rejected: Insufficient balance
Arjun: Rs. 100
```

<details><summary>Hint 1</summary>

Three bugs raise errors: a method without `self`, an attribute that is never stored on the object, and a special method that returns the wrong type.
</details>

<details><summary>Hint 2</summary>

Two bugs produce wrong results without an error. One is a list that every wallet shares. The other is the order of the check and the change in `pay()`: what is the balance after a rejected payment?
</details>

---

### Exercise 8: Shop inventory

Use composition to model the stock of a small electronics shop.

- `Item(name, price, quantity)`
- `Inventory` with:
  - `add_item(item)`: raises `ValueError` if an item with the same name already exists
  - `sell(name, quantity)`: reduces the stock; raises `ValueError(f"No item named {name!r}")` if the item does not exist, and `ValueError(f"Only {stock} {name} in stock")` if there is not enough
  - `total_value()`: the sum of price times quantity for all items
  - `low_stock(threshold=5)`: a list of the names of items whose quantity is below the threshold

Add this stock: USB cable (Rs. 199, 40 units), Phone charger (Rs. 649, 12), Earphones (Rs. 899, 4), Power bank (Rs. 1499, 7). Print the stock value.

Then make three sales, each inside its own `try`/`except`: 9 phone chargers, 10 earphones, and 1 `"Mouse"`. Print `Sold ...` when a sale works and `Error: ...` when it is rejected. Finally, print the stock value again and the low-stock list.

Expected output:

```
Stock value: Rs. 29,837
Sold 9 x Phone charger
Error: Only 4 Earphones in stock
Error: No item named 'Mouse'
Stock value: Rs. 23,996
Low stock: ['Phone charger', 'Earphones']
```

<details><summary>Hint 1</summary>

Inside `Inventory`, store the items in a dictionary: the item name is the key and the `Item` object is the value. Then `sell()` can find an item by name, and `add_item()` can check for a duplicate with `in`.
</details>

<details><summary>Hint 2</summary>

In `sell()`, check both error conditions before changing the quantity, so that a rejected sale changes nothing.
</details>

---

## Project: Bank Account System

Build `my-code/bank.py`, a menu-driven banking program. A bank account is a standard example of encapsulation: the balance changes only through methods that enforce the rules, and every change is recorded in a transaction history.

### Requirements

**`Transaction` class**

- [ ] Stores `kind` (for example `"OPENING"`, `"DEPOSIT"`, `"WITHDRAWAL"`, `"TRANSFER IN"`, `"TRANSFER OUT"`), `amount` and `balance_after`
- [ ] `__str__` returns one aligned line of a statement (see the sample run)

**`BankAccount` class**

- [ ] Class attributes: `BANK_NAME`, `MINIMUM_BALANCE = 500`, and a counter that gives every account a unique number starting at 1001
- [ ] Instance attributes: `account_number`, `owner`, a non-public `_balance` and a non-public `_history` list
- [ ] The opening deposit must be at least the minimum balance, otherwise `__init__` raises `ValueError`; the opening deposit is the first entry in the history
- [ ] `deposit(amount)` and `withdraw(amount)` reject amounts that are zero or negative
- [ ] `withdraw()` refuses any withdrawal that would take the balance below `MINIMUM_BALANCE`
- [ ] `transfer_to(other_account, amount)` moves money between two accounts and records a transaction in **both** histories
- [ ] A rejected operation changes nothing and adds nothing to the history
- [ ] `balance()` returns the balance; `statement()` prints the full history
- [ ] `__str__` and `__repr__` are both defined

**`Bank` class**

- [ ] Stores accounts in a dictionary keyed by account number
- [ ] `open_account(owner, opening_deposit)` creates, stores and returns a new account
- [ ] `get_account(number)` returns the account or raises `ValueError` if it does not exist

**Program**

- [ ] A menu loop: open account, deposit, withdraw, transfer, statement, exit
- [ ] Wrap each menu action in `try`/`except ValueError`, so bad input or a rejected action prints a clear message and the program goes on
- [ ] Text that is not a number prints `Error: Amount must be a number`; the program never crashes

### Sample run

The menu is printed before every `Choose:` prompt. To save space, it is shown only the first time below.

```
=== Python Co-operative Bank ===

1. Open account  2. Deposit  3. Withdraw  4. Transfer  5. Statement  6. Exit
Choose: 1
Owner name: Riya Sharma
Opening deposit: 5000
Opened: Account 1001 | Riya Sharma | Rs. 5,000.00

Choose: 1
Owner name: Arjun Mehta
Opening deposit: 200
Error: Opening deposit must be at least Rs. 500

Choose: 1
Owner name: Arjun Mehta
Opening deposit: 1500
Opened: Account 1002 | Arjun Mehta | Rs. 1,500.00

Choose: 2
Account number: 1001
Amount: 2500
Done. Account 1001 | Riya Sharma | Rs. 7,500.00

Choose: 3
Account number: 1001
Amount: 7200
Error: Insufficient funds: Rs. 7,500.00 available, minimum balance Rs. 500

Choose: 3
Account number: 1001
Amount: abc
Error: Amount must be a number

Choose: 4
From account: 1001
To account: 1002
Amount: 3000
Done. Account 1001 | Riya Sharma | Rs. 4,500.00
      Account 1002 | Arjun Mehta | Rs. 4,500.00

Choose: 5
Account number: 1001
Statement: account 1001 (Riya Sharma)
  OPENING       Rs.   5,000.00   balance Rs.   5,000.00
  DEPOSIT       Rs.   2,500.00   balance Rs.   7,500.00
  TRANSFER OUT  Rs.   3,000.00   balance Rs.   4,500.00

Choose: 5
Account number: 1009
Error: No account with number 1009

Choose: 6
Goodbye.
```

<details><summary>Hint 1: structure</summary>

Write and test the classes first, without a menu. Create two accounts at the bottom of the file, call each method, and print the results. Add the menu only when every method works, including the cases that must be rejected.
</details>

<details><summary>Hint 2: recording history</summary>

Write a small helper method `_record(kind, amount)` that creates a `Transaction` and appends it to `self._history`. Then `deposit()`, `withdraw()` and `transfer_to()` each need only one line to record a change.
</details>

<details><summary>Hint 3: transfers</summary>

The statement must show `TRANSFER OUT` and `TRANSFER IN`, not `WITHDRAWAL` and `DEPOSIT`. Put the withdrawal checks in a helper method, such as `_check_withdrawal(amount)`, that raises `ValueError` when the amount is not allowed. Call it from both `withdraw()` and `transfer_to()`, before any balance changes.
</details>

<details><summary>Hint 4: a clear number message</summary>

Write a small function `read_amount(prompt)`. It calls `float(input(prompt))` inside `try`/`except ValueError`, and in the `except` block raises `ValueError("Amount must be a number")`.
</details>

<details><summary>Hint 5: statement alignment</summary>

Use widths in `Transaction.__str__`: `{self.kind:<13}` pads the kind to 13 characters. `{self.amount:>10,.2f}` right-aligns the amount in 10 characters, with commas and two decimal places.
</details>

### Extensions

1. Add a daily withdrawal limit of Rs. 25,000 per account, stored as a class attribute.
2. Add the date and time to every transaction with `datetime.now().strftime("%d-%m-%Y %H:%M")` (from the `datetime` module).
3. Save all accounts to `bank.json` when the program exits, and load them when it starts (Day 11). You need to turn each object into a dictionary and back.
4. After Day 14: create a `SavingsAccount` subclass that adds an `add_interest(rate)` method.

---

## Completion Checklist

- [ ] All 8 exercises completed (or attempted for 20 minutes with hints)
- [ ] Every class has a `__repr__`, and mutable attributes are created in `__init__`
- [ ] Bank account project completed and tested with invalid input (letters, negative amounts, unknown account numbers, overdrawing)
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

Next: [Day 14: Object-Oriented Programming, Part 2, and Week 2 Review](../day-14-oop-part-2-review/lesson.md)
