# Variables and Operators

![Variables and Operators banner showing typed values and common operators](images/banner-02.svg)

*Variables store values; operators combine and transform those values into new results.*

This chapter covers how C++ stores data in variables and how operators manipulate those values.

Variables are used for storing data in memory during program execution.

## Data Types

C++ has several built-in data types, often called fundamental types or primitives. The integer (whole number) types are `short`, `int`, `long`, and `long long`. The `float`, `double`, and `long double` types are floating-point (real number) types. The `char` type holds a single character, and the `bool` type contains either a true or false value.

| Data Type | Size (Byte) | Description |
|---|---:|---|
| `char` | 1 | Integer or character |
| `short` | 2 | Integer |
| `int` | 4 | Integer |
| `long` | 4 or 8 | Integer |
| `long long` | 8 | Integer |
| `float` | 4 | Single-precision floating-point number |
| `double` | 8 | Double-precision floating-point number |
| `long double` | 8 or 16 | Floating-point number |
| `bool` | 1 | Boolean value |

![Bar chart comparing memory sizes of bool, char, short, int, float, long, and double](images/fig-type-sizes.svg)

*Bigger types can store more, but cost more memory.*

In C++, the exact size and range of the primitive data types are not fixed by the standard; they depend on the system for which the program is compiled. The sizes shown in the previous table are typical on 32-bit systems and are given in C++ bytes. A C++ byte is the minimum addressable unit of memory and is guaranteed to be at least 8 bits (it may be 16 or 32 bits on some systems). By definition, `char` is 1 byte. On modern 32-bit and 64-bit systems, `int` is typically 32 bits. Each integer type in the table must be at least as large as the one preceding it, and each floating-point type must provide at least as much precision as the preceding one.

## Declaring Variables

To declare (create) a variable, you start with the data type you want the variable to hold followed by an identifier, which is the name of the variable. The name may contain letters, digits, and underscores, but it cannot start with a digit. It also cannot contain spaces or special characters, and it must not be a reserved keyword.

![Diagram showing a variable as a named memory box containing a value](images/fig-variable-box.svg)

*Think of a variable as a named box: the name is how you access it, and the value is what it currently stores.*

```cpp
int myInt;  // correct
int 32Int;  // incorrect (starts with number)
int Int 32; // incorrect (contains space)
int Int@32; // incorrect (contains special character)
int new;    // incorrect (reserved keyword)
```

## Assigning Variables

To assign a value to a declared variable, you use an equals sign, which is called the assignment operator (`=`).

```cpp
myInt = 50;
```

The [declaration](glossary.md#declaration) and assignment can be combined into a single statement. When a variable is assigned a value, it then becomes defined.

```cpp
int myInt = 50;
```

When you declare a variable, you can also initialize it by enclosing the value in parentheses or braces. These forms are equivalent to the previous statement.

```cpp
int myInt2(50); // direct initialization
int myInt3{50}; // uniform initialization
```

Several variables of the same type can be declared in one statement using the comma operator (`,`).

```cpp
int x = 1, y = 2, z;
```

Once a variable has been defined (declared and assigned), you can use it by name — for example, to print it. The `endl` manipulator adds a line break to the output stream.

```cpp
cout << x << y << endl; // "12"
```

## Variable Scope

The scope of a variable is the region of code where that variable can be used. In C++, variables may be declared globally or locally. A global variable is declared outside any code block and is accessible from anywhere after its declaration. A local variable is declared inside a function and is accessible only within that function after it has been declared. Their lifetimes also differ: a global variable remains allocated for the duration of the program, while a local variable is destroyed when its function returns.

```cpp
int globalVar; // global variable
int main() { int localVar; } // local variable
```

The default values for these variables are also different. Global variables are automatically initialized to zero by the compiler, whereas local variables are not initialized at all. Uninitialized local variables will therefore contain whatever garbage is already present in that memory location.

```cpp
int globalVar; // initialized to 0

int main()
{
  int localVar; // uninitialized
}
```

Using uninitialized variables is a common programming mistake that can produce unexpected results. It is therefore a good idea to always give your local variables an initial value when they are declared.

```cpp
int main()
{
  int localVar = 0; // initialized to 0
}
```

## Integer Types

There are four integer types you can use depending on how large a number you need the variable to hold.

```cpp
char myChar = 0;   // -128   to +127
short myShort = 0; // -32768 to +32767
int myInt = 0;     // -2^31  to +2^31-1
long myLong = 0;   // -2^31  to +2^31-1
```

C++11 standardized a fifth integer type, `long long`, which is guaranteed to be at least 64 bits in size. Many compilers started to support this data type well before the C++11 standard was complete, including the Microsoft C++ compiler.

```cpp
long long myL2 = 0; // -2^63 to +2^63-1
```

To determine the exact size of a data type, you can use the `sizeof` operator. This operator returns the number of bytes that a data type occupies in the system you are compiling for.

```cpp
cout << sizeof(myChar)  // 1 byte (per definition)
  << sizeof(myShort)    // 2
  << sizeof(myInt)      // 4
  << sizeof(myLong)     // 4
  << sizeof(myL2);      // 8
```

Fixed-sized integer types were added in C++11. These types belong to the `std` [`namespace`](glossary.md#namespace) and can be included through the `cstdint` standard library header.

```cpp
#include <cstdint>
using namespace std;

int8_t myInt8 = 0;   // 8 bits
int16_t myInt16 = 0; // 16 bits
int32_t myInt32 = 0; // 32 bits
int64_t myInt64 = 0; // 64 bits
```

## Signed and Unsigned Integers

By default, all integer types are signed and may therefore contain both positive and negative values. To explicitly declare a variable as signed, use the `signed` keyword.

```cpp
signed char myChar = 0;      // -128 to +127
signed short myShort = 0;    // -32768 to +32767
signed int myInt = 0;        // -2^31 to +2^31-1
signed long myLong = 0;      // -2^31 to +2^31-1
signed long long myL2 = 0;   // -2^63 to +2^63-1
```

If you only need to store positive values, you can declare integer types as unsigned to double their upper range.

```cpp
unsigned char myChar = 0;     // 0 to 255
unsigned short myShort = 0;   // 0 to 65535
unsigned int myInt = 0;       // 0 to 2^32-1
unsigned long myLong = 0;     // 0 to 2^32-1
unsigned long long myL2 = 0;  // 0 to 2^64-1
```

The `signed` and `unsigned` keywords may be used as stand-alone types, which are short for `signed int` and `unsigned int`.

```cpp
unsigned uInt; // unsigned int
signed sInt;   // signed int
```

Similarly, the `short` and `long` data types are abbreviations of `short int` and `long int`.

```cpp
short myShort; // short int
long myLong;   // long int
```

## Numeric Literals

In addition to standard decimal notation, integers can also be assigned by using octal or hexadecimal notation. Octal literals use the prefix `0` and hexadecimal literals start with `0x`. Both numbers shown here represent the same number, which in decimal notation is 50.

```cpp
int myOct = 062;  // octal notation (0)
int myHex = 0x32; // hexadecimal notation (0x)
```

As of C++14, there is a binary notation as well, which uses `0b` as its prefix. This version of the standard also added a digit separator (`'`), which can make it easier to read long numbers. The following binary number represents 50 in decimal notation.

```cpp
int myBin = 0b0011'0010; // binary notation (0b)
```

## Floating-Point Types

The floating-point types can store real numbers with different levels of precision.

```cpp
float myFloat;    // ~7 digits
double myDouble;  // ~15 digits
long double myLD; // typically same as double
```

The precision shown here refers to the total number of digits in the number. A `float` can accurately represent about 7 digits, whereas a `double` can handle around 15. Trying to assign more than seven digits to a `float` means that the least significant digits will get rounded off.

```cpp
myFloat = 12345.678; // rounded to 12345.68
```

Floats and doubles can be assigned by using either decimal or exponential notation. Exponential (scientific) notation is used by adding E or e followed by the decimal exponent.

```cpp
myFloat = 3e2; // 3*10^2 = 300
```

As of C++17, the base may be specified as a hexadecimal value using the `0x` prefix. For such a number, the exponent part may use `p` instead of `e`, so the significand is scaled by a power of 2 rather than 10.

```cpp
myFloat = 0xFp2; // 15*2^2 = 60
```

## Literal Suffixes

An integer literal (constant) is normally treated as an `int` by the compiler, or a larger type if needed to fit the value. Suffixes can be added to the literal to change this evaluation. With integers, the suffix can be a combination of `U` and `L`, for `unsigned` and `long`, respectively. C++11 also added the `LL` suffix for the `long long` type. The order and casing of these letters do not matter.

```cpp
int i = 10;
long l = 10L;
unsigned long ul = 10UL;
```

A floating-point literal is treated as a `double` unless otherwise specified. The `F` or `f` suffix can be used to specify that a literal is of the `float` type instead. Likewise, the `L` or `l` suffix specifies the `long double` type.

```cpp
float f = 1.23F;
double d = 1.23;
long double ld = 1.23L;
```

The compiler implicitly converts literals to whichever type is necessary, so this type distinction for literals is usually not necessary. If the `F` suffix is left out when assigning to a `float` variable, the compiler may give a warning since the conversion from `double` to `float` involves a loss of precision.

## Char Type

The `char` type is commonly used to represent ASCII characters. Such character constants are enclosed in single quotes and can be stored in a variable of `char` type.

```cpp
char c = 'x'; // assigns 120 (ASCII for 'x')
```

The conversion between the number stored in the `char` and the character shown when the `char` is printed occurs automatically.

```cpp
cout << c; // prints 'x'
```

For another integer type to be displayed as a character, it has to be explicitly cast to `char`. The recommended way of doing this is to use a `static_cast` as illustrated below, where the desired type is placed within angle brackets. Another way to perform the type cast is to use the legacy C-style cast by placing the desired data type in parentheses before the variable or constant that is to be converted.

```cpp
int i = c; // assigns 120
cout << i; // prints 120

// Prints 'x'
cout << static_cast<char>(i); // C++ new-style cast
cout << (char)i; // C-style cast
```

There are many ways to represent a character. Typically, ASCII encoding is used by most C++ compilers. In cases where code portability is important, this encoding can be ensured by placing a `u8` prefix before the `char` literal. This prefix was added in C++17 and denotes the UTF-8 (Unicode) encoding, of which ASCII is a subset (the first 128 characters).

```cpp
char ascii = u8'x'; // use UTF-8 encoding
```

UTF-16 and UTF-32 encodings can be represented using the `char16_t` and `char32_t` types, respectively, which were added in C++11. For completeness, C++20 added the `char8_t` type as well, which is used to represent a UTF-8 character and behaves the same as an unsigned `char`. The prefix `U` denotes a UTF-32 character and the `u` prefix a UTF-16 character.

```cpp
char8_t c8 = 'A'; // UTF-8 character
char16_t c16 = u'€'; // UTF-16 character
char32_t c32 = U'€'; // UTF-32 character
```

## Bool Type

The `bool` type can store a Boolean value: either `true` or `false`.

```cpp
bool b = false;
```

When used in an integer context, the Boolean value `false` is converted to zero and `true` is converted to one. Conversely, any value other than zero will be evaluated as `true` in a Boolean context. The following `int` to `bool` conversion is made explicit, as the truncation would otherwise give a compiler warning.

```cpp
int i = false; // 0
int j = true; // 1
bool b = static_cast<bool>(32); // true
```

## Operators

![Figure grouping common C++ operators by category: arithmetic, relational, logical, assignment, bitwise, and increment/other](images/fig-operators.svg)

*Operators are grouped by purpose — for example, arithmetic operators compute values while relational and logical operators produce boolean results.*

Operators are special symbols used to operate on values. The operators that deal specifically with numbers can be grouped into five types: arithmetic, assignment, comparison, logical, and bitwise operators.

## Arithmetic Operators

The arithmetic operators include the four basic arithmetic operations, as well as the modulus operator (`%`), which is used to obtain the division remainder.

```cpp
int i = 3 + 2; // 5, addition
i = 3 - 2; // 1, subtraction
i = 3 * 2; // 6, multiplication
i = 3 / 2; // 1, division
i = 3 % 2; // 1, modulus (division remainder)
```

Notice that the division operator gives an incorrect result. This is because it operates on two integer values and will therefore truncate the result and return an integer. To get the correct value, one of the numbers must be explicitly converted to a floating-point number in one of the following ways.

```cpp
float f1 = 3 / 2.0f; // specify as floating-point number
float f2 = 3 / static_cast<float>(2); // C++ new-style cast
float f3 = 3 / (float)2; // C-style cast
```

## Assignment Operators

The next group is the assignment operators. The most important is the assignment operator (`=`) itself, which assigns a value to a variable.

```cpp
int i = 0; // assignment
```

A common use of the assignment and arithmetic operators is to operate on a variable and then save the result back into that same variable. These operations can be shortened with the combined assignment operators.

```cpp
i += 5; // i = i+5;
i -= 5; // i = i-5;
i *= 5; // i = i*5;
i /= 5; // i = i/5;
i %= 5; // i = i%5;
```

## Increment and Decrement Operators

Another common operation is to increment or decrement a variable by one. This can be simplified with the increment (`++`) and decrement (`--`) operators.

```cpp
i++; // i = i+1;
i--; // i = i-1;
```

Both of these can be used either before or after a variable.

```cpp
i++; // post-increment
i--; // post-decrement
++i; // pre-increment
--i; // pre-decrement
```

The effect on the variable is the same whichever form is used. The difference is that the postfix operator returns the original value before it changes the variable, while the prefix operator changes the variable first and then returns the value.

```cpp
int x, y;
x = 5; y = x++; // y=5, x=6
x = 5; y = ++x; // y=6, x=6
```

## Comparison Operators

The comparison operators compare two values and return true or false. They are mainly used to specify conditions, which are expressions that evaluate to true or false.

```cpp
bool b = (2 == 3); // equal to (false)
b = (2 != 3); // not equal to (true)
b = (2 > 3);  // greater than (false)
b = (2 < 3);  // less than (true)
b = (2 >= 3); // greater than or equal to (false)
b = (2 <= 3); // less than or equal to (true)
```

## Logical Operators

The logical operators are often used together with the comparison operators. “Logical and” (`&&`) evaluates to true if both the left and right sides are true, and “logical or” (`||`) is true if either the left or right side is true. For inverting a Boolean result, there is the logical not (`!`) operator. For both “logical and” and “logical or,” the right side will not be evaluated if the result is already determined by the left side. This behavior is called short-circuiting.

```cpp
bool b = (true && false); // logical and (false)
b = (true || false);      // logical or (true)
b = !(true);         // logical not (false)
```

## Bitwise Operators

The bitwise operators can manipulate individual bits inside an integer. For example, the “bitwise or” operator (`|`) makes the resulting bit 1 if the bits are set on either side of the operator.

```cpp
int i = 5 & 4;  // 101 & 100 = 100 (4)       // and
i = 5 | 4;      // 101 | 100 = 101 (5)       // or
i = 5 ^ 4;      // 101 ^ 100 = 001 (1)       // xor
i = 4 << 1;     // 100 << 1  =1000 (8)       // left shift
i = 4 >> 1;     // 100 >> 1  =  10 (2)       // right shift
i = ~4;         // ~00000100 = 11111011 (-5) // invert
```

The bitwise operators also have combined assignment operators.

```cpp
int i = 5; i &= 4;   // 101 & 100 = 100 (4) // and
i = 5; i |= 4;       // 101 | 100 = 101 (5) // or
i = 5; i ^= 4;       // 101 ^ 100 = 001 (1) // xor
i = 5; i <<= 1;      // 101 << 1  =1010 (10) // left shift
i = 5; i >>= 1;      // 101 >> 1  =  10 (2) // right shift
```

## Operator Precedence

In C++, expressions are normally evaluated from left to right. However, when an expression contains multiple operators, the precedence of those operators decides the order in which they are evaluated. The order of precedence can be seen in the following simplified table, where the operator with the highest precedence will be evaluated first. This same basic order also applies to many other languages, such as C, Java, and C#.

| Precedence | Operators | Notes |
|---:|---|---|
| 1 | `::` | Scope resolution |
| 2 | `()` `[]` `.` `->` `++` `--` (postfix), `type()` `type{}` | Function call, subscript, member access, postfix inc/dec, functional cast |
| 3 | `++` `--` (prefix), `+` `-` `!` `~` `*` `&`, C-style cast, `sizeof`, `co_await`, `new`/`new[]`, `delete`/`delete[]` | Unary, cast, allocation, await |
| 4 | `.*` `->*` | [Pointer](glossary.md#pointer)-to-member |
| 5 | `*` `/` `%` | Multiplicative |
| 6 | `+` `-` | Additive |
| 7 | `<<` `>>` | Shift |
| 8 | `<=>` | Three-way comparison (C++20) |
| 9 | `<` `<=` `>` `>=` | Relational |
| 10 | `==` `!=` | Equality |
| 11 | `&` | Bitwise AND |
| 12 | `^` | Bitwise XOR |
| 13 | `\|` | Bitwise OR |
| 14 | `&&` | Logical AND |
| 15 | `\|\|` | Logical OR |
| 16 | `?:`, `=` `+=` `-=` `*=` `/=` `%=` `<<=` `>>=` `&=` `^=` `\|=`, `throw`, `co_yield` | Conditional, assignment/compound assignment, throw, yield |
| 17 | `,` | Comma |

To give an example, “logical and” (`&&`) binds weaker than relational operators, which in turn bind weaker than arithmetic operators.

```cpp
bool b = 2+3 > 1*4 && 5/5 == 1; // true
```

To make things clearer, parentheses can be used to specify which part of the expression will be evaluated first. As seen in the table, parentheses are among the operators with the greatest precedence.

```cpp
bool b = ((2+3) > (1*4)) && ((5/5) == 1); // true
```

## Example: Basic Arithmetic

This small program combines variables, arithmetic, and output:

```cpp
#include <iostream>
using namespace std;

int main() {
  int a = 10;
  int b = 3;

  cout << "Sum: " << (a + b) << "\n";
  cout << "Product: " << (a * b) << "\n";
  cout << "Integer division: " << (a / b) << "\n";
  cout << "Remainder: " << (a % b) << "\n";
}
```

## Example: Comparison and Logic

```cpp
#include <iostream>
using namespace std;

int main() {
  int age = 20;
  bool hasID = true;

  bool canEnter = (age >= 18) && hasID;
  cout << "Can enter: " << canEnter; // 1 (true)
}
```
## What You Learned

- Variables store data, and every variable has a type.
- C++ supports integers, floating-point numbers, characters, booleans, and `auto` type deduction.
- Operators let you do arithmetic, comparisons, logic, and assignments.

## Exercises

1. Create two integers and print their sum, difference, and product. *(Hint: use `+`, `-`, `*`)*
2. Write a program that checks whether a number is greater than 100. *(Hint: `if (n > 100)` )*
3. Predict the result of `5 + 2 * 3` and then test it in C++. *(Expected: `11` because `*` runs before `+`.)*
4. Declare one variable of each basic type (`int`, `double`, `char`, `bool`) and print each with a label. *(Hint: `cout << "n = " << n;`.)*
5. Swap the values of two integers using only a third variable (do not use `std::swap`). *(Expected: `a = 20, b = 10` after the swap.)*
