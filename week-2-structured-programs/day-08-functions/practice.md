# Day 8: Practice

## Instructions

- Type every line yourself. Do not copy and paste.
- Attempt each exercise for at least 20 minutes before opening a hint.
- Only hints are provided, never full solutions. For a code review, send your code to [Claude](../../HOW-TO-STUDY.md#working-with-claude-as-your-tutor) with `Day 8 review`.
- Save each exercise in `my-code/` as `ex1.py`, `ex2.py`, and so on. Run each one with `python ex1.py`.
- From today, every function you write has a one-line docstring. This is part of each exercise.

---

## Level 1: Fundamentals

### Exercise 1: Greeting function

Define a function `greet_student(name, day)` that prints a greeting. Call it three times, once for each name in the list `["Riya", "Arjun", "Meera"]`, using a `for` loop.

Expected output:

```
Good morning, Riya. Today is Day 8.
Good morning, Arjun. Today is Day 8.
Good morning, Meera. Today is Day 8.
```

<details><summary>Hint</summary>

The function has two parameters. The loop passes the loop variable as the first argument and `8` as the second.

</details>

---

### Exercise 2: Square and parity

Define two functions that **return** values and print nothing:

- `square(n)` returns `n` multiplied by itself
- `is_even(n)` returns `True` if `n` is even, otherwise `False`

Then use both functions in a loop over the numbers 1 to 5.

Expected output:

```
1 squared is 1 (odd)
2 squared is 4 (even)
3 squared is 9 (odd)
4 squared is 16 (even)
5 squared is 25 (odd)
```

<details><summary>Hint 1</summary>

`is_even()` can return the result of a comparison directly: a comparison already evaluates to `True` or `False`, so no `if` statement is needed inside the function.

</details>

<details><summary>Hint 2</summary>

In the loop, a conditional expression (Day 3) can turn the Boolean into the word `even` or `odd`.

</details>

---

### Exercise 3: Temperature converter

Define `celsius_to_fahrenheit(celsius)`, which returns the temperature in Fahrenheit rounded to one decimal place. The formula is `F = C * 9 / 5 + 32`. Print a table for the values `-40, 0, 25, 37, 100`.

Expected output:

```
 -40 C = -40.0 F
   0 C =  32.0 F
  25 C =  77.0 F
  37 C =  98.6 F
 100 C = 212.0 F
```

<details><summary>Hint</summary>

Round inside the function with `round(value, 1)`. Align the columns in the f-string with width specifiers, for example `{celsius:>4}` and `{fahrenheit:>5}`.

</details>

---

## Level 2: Application

### Exercise 4: GST with a default rate

Define `price_with_gst(price, rate=18)`, where `rate` is a percentage. The function returns the price including tax, rounded to 2 decimal places. Make these four calls and print each result:

1. `1000` with the default rate
2. `1000` with a rate of `5`
3. `250` with a rate of `12`, passing **both** arguments as keyword arguments, in the order `rate` first, then `price`
4. `99.99` with the default rate

Expected output:

```
1180.0
1050.0
280.0
117.99
```

<details><summary>Hint</summary>

The rate is a percentage, so divide it by 100 inside the calculation. Keyword arguments can be written in any order.

</details>

---

### Exercise 5: Three results from one function

Define `summarize(numbers)`, which returns three values: the count, the total and the average of a list. Call it with `[72, 95, 64, 88, 31]`, unpack the result into three variables and print them. Then print the result of `summarize([10, 20])` directly, without unpacking.

Expected output:

```
Count: 5, Total: 350, Average: 70.0
(2, 30, 15.0)
```

<details><summary>Hint</summary>

`return a, b, c` returns a tuple. `count, total, average = summarize(...)` unpacks it. The built-in functions `len()` and `sum()` do most of the work.

</details>

---

### Exercise 6: Password strength

Define `password_strength(password)`, which returns `"Weak"`, `"Medium"` or `"Strong"` using **early returns**:

- fewer than 8 characters: `"Weak"`
- 8 or more characters but no digit: `"Medium"`
- 12 or more characters and at least one digit: `"Strong"`
- anything else: `"Medium"`

Test it with the four passwords shown in the expected output. Print each password left-aligned in a width of 14 characters, followed by its strength.

Expected output:

```
abc           Weak
sunshine      Medium
chai1234      Medium
sunshine2026  Strong
```

<details><summary>Hint 1</summary>

Check the rules in order, with one `if` and one `return` per rule. The final `return` handles "anything else".

</details>

<details><summary>Hint 2</summary>

To find out whether the password contains a digit, loop over its characters and use the string method `isdigit()` on each one: `char.isdigit()` returns `True` when `char` is a digit from 0 to 9. Store the answer in a Boolean variable that starts as `False`.

</details>

---

## Level 3: Challenge

### Exercise 7: Fix the function

A shop gives a 10% discount, plus an extra 5% during a festival offer. This code is meant to print the final price of a Rs. 1000 item, but it crashes. Fix it so that the function takes the two discount percentages as parameters with default values (`discount_percent=10` and `festival_percent=5`), uses no global variables and **returns** the final price. The call `apply_discount(1000)` must still work.

```python
discount_percent = 10


def apply_discount(price):
    discount_percent = discount_percent + 5
    print(price - price * discount_percent / 100)


final = apply_discount(1000)
print(f"Final price: Rs. {final}")
```

Expected output:

```
Final price: Rs. 850.0
```

<details><summary>Hint 1</summary>

Run the original code first and read the last line of the traceback. Which kind of variable does Python think `discount_percent` is inside the function, and why?

</details>

<details><summary>Hint 2</summary>

There is a second bug that appears after the first is fixed: the function prints its result. What does a function return when it has no `return` statement?

</details>

---

### Exercise 8: Refactor a report

The script below repeats the same logic three times. Rewrite it with three functions, `average(marks)`, `grade(average_mark)` and `print_report(name, marks)`, so that each calculation and each grading rule is written only once. The output must stay exactly the same.

```python
riya = [92, 88, 95]
riya_avg = sum(riya) / len(riya)
if riya_avg >= 90:
    riya_grade = "A"
elif riya_avg >= 75:
    riya_grade = "B"
elif riya_avg >= 60:
    riya_grade = "C"
else:
    riya_grade = "D"
print(f"Riya   Total: {sum(riya):>3}  Average: {riya_avg:>5.1f}  Grade: {riya_grade}")

arjun = [70, 65, 81]
arjun_avg = sum(arjun) / len(arjun)
if arjun_avg >= 90:
    arjun_grade = "A"
elif arjun_avg >= 75:
    arjun_grade = "B"
elif arjun_avg >= 60:
    arjun_grade = "C"
else:
    arjun_grade = "D"
print(f"Arjun  Total: {sum(arjun):>3}  Average: {arjun_avg:>5.1f}  Grade: {arjun_grade}")

meera = [55, 62, 48]
meera_avg = sum(meera) / len(meera)
if meera_avg >= 90:
    meera_grade = "A"
elif meera_avg >= 75:
    meera_grade = "B"
elif meera_avg >= 60:
    meera_grade = "C"
else:
    meera_grade = "D"
print(f"Meera  Total: {sum(meera):>3}  Average: {meera_avg:>5.1f}  Grade: {meera_grade}")
```

Expected output:

```
Riya   Total: 275  Average:  91.7  Grade: A
Arjun  Total: 216  Average:  72.0  Grade: C
Meera  Total: 165  Average:  55.0  Grade: D
```

<details><summary>Hint 1</summary>

`grade()` is a good place for early returns: one `if` and one `return` per grade boundary.

</details>

<details><summary>Hint 2</summary>

The names in the output are padded to a width of 6. A format specifier such as `{name:<6}` does this, so `print_report()` works for any name.

</details>

<details><summary>Hint 3</summary>

When you finish, count the lines. The refactored version should be shorter, and adding a fourth student should take one line.

</details>

---

## Project: Contact Book v2

Refactor your Week 1 contact book (`week-1-basics/day-06-dicts-sets/my-code/contact_book.py`) into functions. Create `my-code/contact_book_v2.py`. The program must behave exactly as before; only its structure changes. If you did not complete the Week 1 version, build this one directly.

### Requirements

- [ ] The `contacts` dictionary is created inside `main()` and passed to the other functions as an argument. No function reads or changes a global variable (constants are allowed).
- [ ] These functions exist, each with a one-line docstring:

| Function | Job | Returns |
|---|---|---|
| `normalize_name(name)` | strip spaces and convert to lowercase | the cleaned name |
| `add_contact(contacts, name, phone, city, email="")` | add a new contact if the name is not taken | `True` if added, `False` if the name already exists |
| `find_contact(contacts, name)` | look up one contact | the details dictionary, or `None` |
| `update_phone(contacts, name, new_phone)` | change the phone number | `True` if updated, `False` if not found |
| `delete_contact(contacts, name)` | remove a contact | `True` if deleted, `False` if not found |
| `format_contact(name, details)` | build the display text for one contact | a multi-line string |
| `city_counts(contacts)` | count contacts per city | a dictionary such as `{"Pune": 2}` |
| `show_menu()` | print the menu | `None` |
| `main()` | run the menu loop and handle input | `None` |

- [ ] As in Week 1, names are stored in lowercase (use `normalize_name()`) and displayed in title case: `riya` is shown as `Riya`.
- [ ] Only `main()` and `show_menu()` call `print()` or `input()`. Every other function returns its result.
- [ ] An empty email is displayed as `-`.
- [ ] The script ends with a single call: `main()`.

### Sample run

```
CONTACT BOOK
1. Add contact
2. Search contact
3. Update phone
4. Delete contact
5. Show all
6. Stats
7. Quit
Choose: 1
Name: Riya
Phone: 98765-43210
City: Pune
Email (optional):
Riya added.
Choose: 1
Name: riya
Phone: 91234-56789
City: Delhi
Email (optional):
Riya already exists.
Choose: 2
Name: RIYA
Name : Riya
Phone: 98765-43210
Email: -
City : Pune
Choose: 4
Name: Kabir
Not found.
Choose: 7
Goodbye.
```

### Extensions

1. Add `search_contacts(contacts, text)`, which returns a sorted list of every name that contains `text`. Typing `ri` should find both `Riya` and `Rishi`.
2. Test your functions without the menu. Below `main()`, temporarily comment out the `main()` call and write lines such as `print(add_contact({}, "Riya", "1", "Pune"))` to check that each function returns what its docstring promises. On Day 16 you will learn to write these checks as automated tests.

---

## Completion Checklist

- [ ] All 8 exercises completed, or attempted for 20 minutes each with hints
- [ ] Every function written today has a one-line docstring
- [ ] Contact Book v2 built, and it behaves the same as the Week 1 version
- [ ] Self-Check score of 4 out of 5 or better
- [ ] Code committed and pushed to GitHub

For a code review, send `Day 8 review` together with your code.

Next: [Day 9: Advanced Function Arguments and Comprehensions](../day-09-functions-advanced/lesson.md)
