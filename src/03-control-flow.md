# Control Flow

![Control flow banner showing a condition that branches to different paths](images/banner-03.svg)

*Control-flow statements decide which path the program takes and when code repeats.*

This chapter shows how to choose between paths and repeat work using C++ control-flow statements.

Conditional statements execute different code blocks depending on the conditions.

## If Statement

The `if` statement executes only if the expression inside the parentheses evaluates to `true`. In C++, this does not have to be a Boolean expression: any expression that evaluates to a number works, where zero is `false` and all other numbers are `true`.

![Flow diagram showing how an if/else condition chooses one of two paths](images/fig-if-else.svg)

*An `if` statement checks a condition: if it is true, one block runs; otherwise the `else` block can run.*

```cpp
if (x < 1) {
  cout << x << " < 1";
}
```

To test for other conditions, the `if` statement can be extended by any number of `else if` clauses.

```cpp
else if (x > 1) {
  cout << x << " > 1";
}
```

The `if` statement can have one `else` clause at the end, which will execute if all previous conditions are false.

```cpp
else {
  cout << x << " == 1";
}
```

As for the curly brackets, they can be left out if only a single statement needs to be executed conditionally. However, it is considered good practice to include them since they improve readability.

```cpp
if (x < 1)
cout << x << " < 1";
else if (x > 1)
cout << x << " > 1";
else
cout << x << " == 1";
```

## Switch Statement

The `switch` statement checks for equality between an integer and a series of `case` labels and then passes execution to the matching case. It may contain any number of `case` clauses as well as a `default` label for handling all other cases.

```cpp
switch (x)
{
  case 0: cout << x << " is 0"; break;
  case 1: cout << x << " is 1"; break;
  default: cout << x << " is not 0 or 1"; break;
}
```

The statements after each `case` label end with the `break` keyword to skip the rest of the `switch`. If `break` is left out, execution falls through to the next case, which is useful when several cases should be handled the same way.

![Flow chart of a switch statement branching to case 0, case 1, and default](images/fig-switch-flow.svg)

*One matching case runs; `default` handles everything else.*

## Ternary Operator

In addition to the `if` and `switch` statements, C++ has the ternary operator (`?:`), which can replace a single `if`/`else` clause. This operator takes three expressions. If the first one is `true`, then the second expression is evaluated and returned, and if it is `false`, the third one is evaluated and returned.

```cpp
double x = 0.7;
x = (x < 0.5) ? 0 : 1; // ternary operator (?:)
```

Because C++ allows expressions to be used as stand-alone code statements, the ternary operator can be used not only as an expression but also as a statement.

```cpp
(x < 0.5) ? x = 0 : x = 1; // alternative syntax
```

The programming term `expression` refers to code that evaluates to a value, whereas a `statement` is a code segment that ends with a semicolon or a closing curly bracket.

## Initializers

It is best to keep a variable's scope limited to the code that uses it. This avoids cluttering the enclosing `namespace` and prevents name clashes later. To help with this, C++17 allows an `if` statement to declare and initialize a variable in an initializer before the condition. The variable is then visible only within the `if` statement and any accompanying `else` clauses.

```cpp
int a = 2, b = 3;
// ...
if (int sum = a+b; sum == 5) {
  cout << sum << " is 5";
}
```

Switch statements may also use an initializer as of C++17. Like the `if` statement, this feature helps avoid potential name clashes by limiting the scope of the variable to within the `switch` statement.

```cpp
switch (int sum = a+b; sum) {
  case 5: cout << sum << " is 5"; break;
}
```

## Loops

![Figure comparing while, for, and do-while loops and their check/run/repeat steps](images/fig-loops.svg)

*Each loop form repeats work differently: `while` checks first, `for` combines initialization, condition, and step, and `do-while` runs the body before checking.*

C++ provides three loop structures for executing a block of code multiple times. Like the `if` statement, a loop's curly brackets can be left out if the body is a single statement.

## While Loop

The `while` loop runs the code block only if its condition is true, and it keeps looping as long as the condition remains true. The condition is checked only at the start of each iteration.

```cpp
int i = 0;
while (i < 10) {
  cout << i++; // 0-9
}
```

## Do-while Loop

The `do`-`while` loop works in the same way as the `while` loop, except that it checks the condition after the code block. It will therefore always run through the code block at least once, in contrast with the while loop. Notice that this loop ends with a semicolon.

```cpp
int j = 0;
do {
  cout << j++; // 0-9
} while (j < 10);
```

## For Loop

The `for` loop runs a code block a set number of times. It has three parts: the first initializes a counter (runs once before the loop starts), the second is the condition checked before each iteration, and the third updates the counter after each iteration. A counter declared in the first part is scoped to the loop and is not accessible after it ends.

```cpp
for (int k = 0; k < 10; ++k) {
  cout << k; // 0-9
}
```

The `for` loop has several variations. For instance, the first and third parameters can be split into several statements by using the comma operator.

```cpp
for (int k = 0, m = 0; k < 5; ++k, m--) {
  cout << k+m; // "00000"
}
```

Any of the three parameters can be left out. A few examples:

```cpp
for (;;) {
  // infinite loop
}

for (int i = 0; i < 10; ) {
  // increment i inside of loop
}

int counter = 0;
for (; counter < 10; ++counter) {
  // ...
}
// make counter usable outside of loop
```

C++11 introduced a range-based `for` loop syntax for iterating through arrays and other [container](glossary.md#container) types. At each iteration, the next element in the array is bound to the specified variable, in this case a [reference](glossary.md#reference) variable, and the loop continues until it has gone through the entire array.

```cpp
int a[3] = {1, 2, 3};
for (int &i : a) {
  cout << i; // "123"
}
```

C++20 extended the range-based `for` loop by allowing it to include an initializer. This is useful for keeping scopes tight when iterating over a temporary container that is only needed for the duration of the loop.

```cpp
for (int a[3] = {1, 2, 3}; int &i : a) {
  cout << i; // "123"
}
```

## Break and Continue

Two jump statements can be used inside loops: `break` and `continue`. The `break` keyword ends the loop structure, and `continue` skips the rest of the current iteration and continues at the beginning of the next iteration.

```cpp
for (int i = 0; i < 10; i++)
{
  if (i == 5) break; // end loop
  if (i == 3) continue; // start next iteration
  cout << i; // "0124"
}
```

![Loop diagram showing continue looping back and break exiting the loop](images/fig-break-continue.svg)

*`continue` jumps to the next iteration; `break` leaves the loop.*

## Example: Number Check

This example combines a condition and a loop:

```cpp
#include <iostream>
using namespace std;

int main() {
  int n = 7;

  if (n % 2 == 0) {
    cout << n << " is even\n";
  } else {
    cout << n << " is odd\n";
  }

  for (int i = 1; i <= 3; i++) {
    cout << "Count: " << i << "\n";
  }
}
```

## Example: Simple Menu with Switch

```cpp
#include <iostream>
using namespace std;

int main() {
  int choice = 2;

  switch (choice) {
    case 1: cout << "Start\n"; break;
    case 2: cout << "Settings\n"; break;
    case 3: cout << "Exit\n"; break;
    default: cout << "Unknown option\n";
  }
}
```

## Example: While Loop

```cpp
#include <iostream>
using namespace std;

int main() {
  int i = 1;
  while (i <= 5) {
    cout << i << " ";
    i++;
  }
  // prints: 1 2 3 4 5
}
```

## Goto Statement

A third jump statement worth knowing about is `goto`, which performs an unconditional jump to a specified label. This instruction is almost never used since it tends to make the flow of execution difficult to follow.

```cpp
goto myLabel; // jump to label
myLabel: // label declaration
```
## What You Learned

- `if`, `else if`, and `else` let programs make decisions.
- `switch` is useful for choosing between known values.
- Loops (`while`, `do-while`, `for`) repeat code.
- `break` and `continue` change loop behavior.

## Exercises

1. Write a program that prints whether a number is positive, negative, or zero. *(Hint: use `if / else if / else`.)*
2. Print numbers from 1 to 10 using a `for` loop. *(Expected: `1 2 3 4 5 6 7 8 9 10`.)*
3. Use a `switch` to print the name of a day (1–7). *(Hint: `case 1: cout << "Monday"; break;`.)*
4. Print only the even numbers from 1 to 20 using a `for` loop. *(Hint: `if (i % 2 == 0) cout << i;`.)*
5. Use a `while` loop to compute the sum of the digits of a number. *(Expected: `1234` gives `10`.)*
