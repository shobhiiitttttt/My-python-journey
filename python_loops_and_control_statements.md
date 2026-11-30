# Python Loops & Loop Control Statements

Beginner-level notes covering `for` loops, `while` loops, `break`,
`continue`, and `pass`.

------------------------------------------------------------------------

## 1. Introduction to Loops

Loops are used to execute a block of code repeatedly. They help us avoid
writing the same instructions multiple times.

Python has two main types of loops:

1.  `for` loop
2.  `while` loop

## 2. The `for` Loop

A `for` loop iterates over the items in a sequence, such as a list,
tuple, string, or range.

### Syntax

``` python
for variable in sequence:
    # Code to execute
```

### Example 1: Iterating Through a List

``` python
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)
```

**Output:**

``` text
apple
banana
mango
```

The loop takes each item from the list, one at a time, and stores it in
`fruit`.

### Example 2: Using `range()`

The `range()` function generates a sequence of numbers.

``` python
for i in range(5):
    print(i)
```

**Output:**

``` text
0
1
2
3
4
```

The stop value is excluded, so `range(5)` generates numbers from `0` to
`4`.

### Understanding `range()`

The general syntax is:

``` python
range(start, stop, step)
```

-   `start`: Starting value (default is `0`).
-   `stop`: The loop stops before this value. It is not included.
-   `step`: The amount by which the value changes each time (default is
    `1`).

**Example:**

``` python
for i in range(1, 10, 2):
    print(i)
```

**Output:**

``` text
1
3
5
7
9
```

### Example 3: Iterating Through a String

``` python
name = "Python"

for character in name:
    print(character)
```

**Output:**

``` text
P
y
t
h
o
n
```

A string is a sequence of characters, so a `for` loop can visit each
character.

## 3. The `while` Loop

A `while` loop repeatedly executes a block of code as long as its
condition is `True`.

### Syntax

``` python
while condition:
    # Code to execute
```

### Example 1: Basic `while` Loop

``` python
count = 1

while count <= 5:
    print(count)
    count += 1
```

**Output:**

``` text
1
2
3
4
5
```

### How Does It Work?

1.  Initially, `count` is `1`.
2.  Python checks whether `count <= 5`.
3.  If the condition is `True`, the loop body executes.
4.  `count += 1` increases the value of `count` by one.
5.  Python checks the condition again.
6.  The loop ends when the condition becomes `False`.

### Example 2: Countdown

``` python
count = 5

while count > 0:
    print(count)
    count -= 1

print("Finished!")
```

**Output:**

``` text
5
4
3
2
1
Finished!
```

### Infinite `while` Loop

An infinite loop continues running because its condition never becomes
`False`.

``` python
while True:
    print("Hello, Python!")
```

This loop continues until it is interrupted or terminated.

**Important:** Make sure a `while` loop has a way to stop, unless an
infinite loop is intentional.

## 4. The `break` Statement

The `break` statement immediately terminates the nearest enclosing loop,
even if the loop could otherwise continue.

### Example

``` python
for i in range(1, 10):
    if i == 5:
        break

    print(i)
```

**Output:**

``` text
1
2
3
4
```

### How Does It Work?

-   The loop starts with `i = 1`.
-   When `i` becomes `5`, the condition `i == 5` is `True`.
-   `break` terminates the loop immediately.
-   The remaining iterations do not execute.

**Key point:** `break` exits the nearest enclosing loop.

## 5. The `continue` Statement

The `continue` statement skips the remaining code in the current
iteration and moves to the next iteration of the loop.

### Example

``` python
for i in range(1, 6):
    if i == 3:
        continue

    print(i)
```

**Output:**

``` text
1
2
4
5
```

### How Does It Work?

-   The loop starts from `1`.
-   When `i` becomes `3`, the `continue` statement executes.
-   Python skips the `print(i)` statement for that iteration.
-   The loop continues with the next value, `4`.

**Key point:** `continue` skips only the current iteration. It does not
terminate the loop.

## 6. The `pass` Statement

The `pass` statement does nothing when executed. It is used as a
placeholder when Python requires a statement but you do not want to
write the implementation yet.

### Example 1: `pass` Inside a Loop

``` python
for i in range(5):
    pass

print("Loop completed")
```

**Output:**

``` text
Loop completed
```

The loop runs five iterations, but `pass` performs no action during
them.

### Example 2: `pass` Inside an `if` Statement

``` python
age = 20

if age >= 18:
    pass
else:
    print("Minor")
```

**Output:**

``` text
```

No output is produced because the condition is `True` and the `if` block
contains only `pass`.

**Key point:** `pass` is a placeholder. It does not skip an iteration or
terminate a loop.

## 7. Difference Between `break`, `continue`, and `pass`

  -----------------------------------------------------------------------
  Statement                           What it does
  ----------------------------------- -----------------------------------
  `break`                             Terminates the nearest enclosing
                                      loop.

  `continue`                          Skips the rest of the current
                                      iteration and moves to the next
                                      one.

  `pass`                              Does nothing; acts as a
                                      placeholder.
  -----------------------------------------------------------------------

### Quick Visualisation

-   **`break`:** `1 → 2 → 3 → STOP`
-   **`continue`:** `1 → 2 → SKIP 3 → 4 → 5`
-   **`pass`:** The loop continues normally; the `pass` statement has no
    effect.

## 8. Difference Between `for` and `while` Loops

  -----------------------------------------------------------------------
  `for` Loop                          `while` Loop
  ----------------------------------- -----------------------------------
  Iterates over a sequence or         Repeats while a condition is
  iterable.                           `True`.

  Commonly used when iterating        Commonly used when repetition
  through items or a known range.     depends on a condition.

  Python gets the next item from the  The programmer usually updates the
  iterable automatically.             condition-related variable.

  Example: `for i in range(5):`       Example: `while count < 5:`
  -----------------------------------------------------------------------

## 9. Nested Loops

A nested loop is a loop inside another loop.

### Example

``` python
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)
```

**Output:**

``` text
1 1
1 2
2 1
2 2
3 1
3 2
```

For every iteration of the outer loop, the inner loop completes all its
iterations.

## 10. Common Beginner Mistakes

1.  **Forgetting to update a `while` loop variable**

    This can create an unintended infinite loop.

    ``` python
    count = 1

    while count <= 5:
        print(count)
        count += 1
    ```

2.  **Using `=` instead of `==` in a comparison**

    -   `=` assigns a value.
    -   `==` compares two values.

3.  **Forgetting that `range()` excludes the stop value**

    ``` python
    for i in range(1, 5):
        print(i)
    ```

    This prints `1, 2, 3, 4`, not `5`.

4.  **Confusing `break` and `continue`**

    -   `break` ends the loop.
    -   `continue` skips the current iteration.

5.  **Incorrect indentation**

    Python uses indentation to identify the statements inside a loop.

## 11. Practice Questions

Try solving these questions without looking at the solutions.

### Beginner Level

1.  Print numbers from `1` to `10` using a `for` loop.
2.  Print numbers from `10` to `1` using a `while` loop.
3.  Print all even numbers between `1` and `20`.
4.  Calculate the sum of numbers from `1` to `100`.
5.  Print each character of your name using a `for` loop.

### Loop Control Statements

6.  Print numbers from `1` to `10`, but stop when the number reaches `6`
    using `break`.
7.  Print numbers from `1` to `10`, but skip `5` using `continue`.
8.  Write a loop that uses `pass` as a placeholder.
9.  Print all odd numbers between `1` and `20` using `continue`.
10. Create a multiplication table for a number entered by the user.

------------------------------------------------------------------------

## 12. Quick Revision

-   **Loop:** Repeats a block of code.
-   **`for`:** Iterates over a sequence or iterable.
-   **`while`:** Repeats while a condition is `True`.
-   **`range()`:** Generates a sequence of integers.
-   **`break`:** Terminates the nearest enclosing loop.
-   **`continue`:** Skips the current iteration.
-   **`pass`:** Does nothing; used as a placeholder.
-   **Nested loop:** A loop inside another loop.
-   **Infinite loop:** A loop that does not stop on its own.

------------------------------------------------------------------------

**End of Notes**
