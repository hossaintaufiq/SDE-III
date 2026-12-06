# Day 1 Guide — Python Basics

Work through topics in order. For each: **type the code yourself** (don't paste), run it, answer the "Find out" questions. Tick the box in `PROGRESS.md` when done.

Run a file: `python day-1.py`  ·  Playground: `python` (REPL, exit with `exit()`)

---

## Topic 1 — Variables & Dynamic Typing
**Know:** a variable is a name bound to an object. Types belong to objects, not names.

**Code** (`t1.py`):
```python
x = 10
print(type(x), id(x))
x = "hello"
print(type(x), id(x))

a = b = 5
a, b = b, a + 1        # swap / tuple unpacking
print(a, b)

a = [1, 2]
b = a
b.append(3)
print(a)               # predict first!
```
**Find out:** What does `id()` return? Why did `a` change when you edited `b`? What's the difference between `==` and `is`?

## Topic 2 — Numbers
**Know:** `int` (unlimited size), `float`, `complex`, operators.

**Code** (`t2.py`):
```python
print(7 / 2, 7 // 2, 7 % 2, 2 ** 100, -7 // 2)
print(divmod(17, 5), round(3.14159, 2), abs(-4))
print(0.1 + 0.2 == 0.3)
import math
print(math.isclose(0.1 + 0.2, 0.3))
print(int("42") + 1, float("3.5"), int(3.9))
print(1_000_000, 0b101, 0xFF, 1e3)
```
**Find out:** Why is `-7 // 2` equal to `-4`? Why does `0.1 + 0.2 != 0.3`? What is `2 ** 1000`?

## Topic 3 — Strings
**Know:** immutable sequences of characters.

**Code** (`t3.py`):
```python
s = "Python Week"
print(s[0], s[-1], s[0:6], s[::-1], len(s))
print(s.lower(), s.split(), "-".join(["a", "b", "c"]))
print(s.replace("Week", "Day"), s.startswith("Py"), s.find("W"))
name, n = "Ada", 3
print(f"{name} has {n} items, pi={3.14159:.2f}, {n:05d}")
print("""multi
line""")
# s[0] = "J"   # try it: what error?
```
**Find out:** What does `[start:stop:step]` do? What is a raw string `r"\n"`? Why are strings immutable?

## Topic 4 — Booleans, None, Comparisons
**Know:** truthiness, short-circuiting, chained comparisons.

**Code** (`t4.py`):
```python
print(bool(0), bool(""), bool([]), bool(None), bool("0"), bool([0]))
print(1 < 5 < 10, 5 == 5.0, "a" < "b")
print(0 or "default", "x" and "y", not None)
v = None
print(v is None)
```
**Find out:** What do `or` / `and` actually return? Why use `is None` instead of `== None`?

## Topic 5 — Control Flow
**Know:** indentation is syntax. `if/elif/else`, `for`, `while`, `range`, `break`, `continue`, loop-`else`.

**Code** (`t5.py`):
```python
n = 15
if n % 15 == 0: print("FizzBuzz")
elif n % 3 == 0: print("Fizz")
else: print(n)

for i in range(0, 10, 2): print(i, end=" ")
print()
for i, ch in enumerate("abc"): print(i, ch)

count = 0
while True:
    count += 1
    if count == 3: continue
    if count > 5: break
    print(count)

for i in range(2, 5):
    if i == 7: break
else:
    print("loop finished without break")   # when does this run?
```
**Find out:** What does `range(5)` produce? When does a loop's `else` run? What's `enumerate` for?

## Topic 6 — Input/Output
**Code** (`t6.py`):
```python
name = input("Name: ")
age = int(input("Age: "))
print("Hi", name, "next year you'll be", age + 1, sep=" | ", end="!\n")
```
**Find out:** What type does `input()` always return? What happens if the user types `abc` for age?

## Topic 7 — Getting Help (you already started this)
```python
help(str.split)
print(dir(str))
import math; print(dir(math))
```
**Find out:** How do you read docs from the REPL? What are `__dunder__` names (just notice them)?

---

## Exercises (`exercises-1.py`)
1. FizzBuzz 1–100
2. Reverse a string without `[::-1]`, then with it
3. Count vowels in a sentence
4. Print all primes below 100
5. Number-guessing game (`input`, `while`, `if`) with hints "higher/lower"
6. Bonus: Collatz sequence length for a given n

## Self-check (answer without running code)
- `type(3 / 1)`? `type(3 // 1)`?
- `"abc" * 2`? `"abc"[5]`? `"abc"[1:99]`?
- `bool("False")`?
- What's printed by `for i in range(3): pass; print(i)`?
