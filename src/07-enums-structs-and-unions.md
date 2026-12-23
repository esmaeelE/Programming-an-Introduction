# Enums, Structs, and Unions

![Enums, Structs, and Unions banner showing the three user-defined type shapes](images/banner-07.svg)

*Enums name a fixed set of choices; `structs` group fields; `unions` overlay fields in one storage.*

This chapter introduces user-defined types for grouping and constraining related data.

An `enum` is a user-defined type consisting of a fixed list of named constants. In the following example, the [enumeration](glossary.md#enum-enumeration) type is called `Color`, and it contains three constants: `red`, `green`, and `blue`.

```cpp
enum class Color { red, green, blue };
```

The `Color` type can be used to create variables that may hold one of these constant values. Constants of an `enum class` must be prefixed with the type name, as seen here.

```cpp
int main()
{
  Color c = Color::red;
}
```

## Enum Example

The `switch` statement provides a good example of when enumerations can be useful. Compared to using ordinary constants, the enumeration has the advantage that it allows the programmer to clearly specify what values a variable should be allowed to contain.

```cpp
switch (c)
{
  case Color::red:   break;
  case Color::green: break;
  case Color::blue:  break;
}
```

![Figure mapping Color enumerators to their underlying integer values](images/fig-enum-map.svg)

*Each enumerator corresponds to an underlying integer value (0, 1, 2 by default), while the `enum` name keeps the code type-safe.*

## Enum Constant Values

Usually, there is no need to know the underlying values that the constants represent, but in some cases, it can be useful. By default, the first constant in the `enum` list has the value zero, and each successive constant is one value higher.

```cpp
enum class Color
{
  red,    // 0
  green,  // 1
  blue    // 2
};
```

These default values can be overridden by assigning values to the constants. The values can be computed and do not have to be unique. A constant that is not assigned a value will have a value one higher than the previously assigned `enum` value.

```cpp
enum class Color
{
  red = 5,          // 5
  green = red,      // 5
  blue = green + 2, // 7
  yellow            // 8
};
```

## Enum Scope

An `enum` does not have to be declared globally. It can also be placed within a `class` as a `class` member or locally within a function.

```cpp
class MyClass
{
  enum class Color { red, green, blue };
};

void myFunction()
{
  enum class Color { red, green, blue };
}
```

## Weakly Typed Enums

The `enum` `class` type described so far was introduced in C++11 to provide a safer alternative to the weakly typed `enum` inherited from C. This legacy `enum` is defined in the same way as the `enum` `class`, but without the `class` keyword.

```cpp
// Weakly typed enum
enum Speed
{
  fast, normal, slow
};
```

With this weakly typed `enum`, the specified constants do not belong within the scope of the `enum` name. Such an `enum` constant can therefore be referenced even without qualifying it with the `enum` name.

```cpp
Speed s1 = fast;
Speed s2 = Speed::normal;
```

Prefer `enum` `classes` over weakly typed `enums`: they are type-safe and their constants are scoped to the `enum` name. Since `enum` `classes` are strongly typed, they will not implicitly convert to integer types.

```cpp
// Weakly typed enum
enum Speed { fast, normal, slow };
Speed s = fast;
if (s == fast) {} // ok
if (s == 0) {} // ok

// Strongly typed enum
enum class Color { red, green, blue };
Color c = Color::red;
if (c == Color::red) {} // ok
if (c == 0) {} // error
```

C++20 added the ability to import an `enum` `class` into the local scope with a `using` statement. This avoids needless repetition of the `enum` `class` name, by making the `enum` `class` members accessible like regular `enum` members within a specific scope. Be sure not to import `enums` into too large a scope, or the main advantage of using strongly typed `enums` is lost.

```cpp
#include <iostream>
using namespace std;
enum class Color { red, green, blue };
void colorPrint(Color c)
{
  // Import enum members to local scope
  using enum Color;
  switch (c)
  {
    case red: cout << "red";
    case green: cout << "green";
    case blue: cout << "blue";
  }
}
```

## Enum Constant Type

The underlying integer type of the regular `enum` is not defined by the standard and may vary between implementations. In contrast, an `enum` `class` always uses the `int` type by default. For both types of `enums`, the type can be overridden to another integer type, as in the following example.

```cpp
// Enum with constant type set to unsigned short
enum class MyEnum : unsigned short {};
```

## Structs and Unions

![Figure comparing a struct's sequential layout with a union's shared layout](images/fig-struct-union.svg)

*A [`struct`](glossary.md#struct) stores its members one after another; a `union` stores all members at the same address.*

## Structs

A `struct` in C++ is equivalent to a `class`, except that members of a `struct` default to `public` access, instead of `private` access as in `classes`. By convention, `structs` are used instead of `classes` to represent simple data structures that mainly contain `public` fields.

![Diagram showing a struct containing multiple named fields](images/fig-struct-memory.svg)

*A `struct` groups related values into one object.*

```cpp
struct Point
{
  int x, y; // public
};
class Point
{
  int x, y; // private
};
```

![Figure showing a struct's fields laid out sequentially in memory with byte offsets](images/fig-struct-layout.svg)

*Struct fields occupy separate memory in declaration order (with possible padding for alignment).*

## Struct Initialization

To declare objects of a `struct`, you use the normal declaration syntax.

```cpp
Point p, q; // object declarations
```

An alternative syntax sometimes used with `structs` (and `classes`) is to declare the objects when the `struct` is defined by placing the object names before the final semicolon. This position is known as the declarator list and can contain a comma-separated sequence of declarators.

```cpp
struct Point
{
  int x, y;
} r, s; // object declarations
```

When using a declarator list, the name of the `struct` may optionally be omitted. This is called an anonymous `struct`.

```cpp
struct
{
  int x, y;
} r, s;
```

[Aggregate](glossary.md#aggregate) initialization is also commonly used with `structs`, since this syntactic shortcut only works for the aggregate types: array, `class`, `struct`, and `union`. For this initialization to work, the type must not include any `private` or `protected` non-`static` fields.

```cpp
int main()
{
  // Aggregate initialization
  Point p = { 2, 3 };
}
```

For compilers supporting C++11 or later versions, the uniform initialization syntax is preferred, as it removes the distinction between initialization of aggregate and non-aggregate types.

```cpp
int main()
{
  // Uniform initialization
  Point q { 2, 3 };
}
```

## Union

A `union` is similar to a `struct`, but all its members share the same memory location. A `union` is therefore only as large as its largest member (here, the 4-byte `int`).

```cpp
union Mix
{
  char c;  // 1 byte
  short s; // 2 bytes
  int i;   // 4 bytes
} m;
```

![Figure showing union members sharing the same memory region starting at offset 0](images/fig-union-layout.svg)

*Every `union` member starts at offset 0, so the `union` is only as large as its largest member.*

This means that the `union` type can be used to store only one value at a time, because changing one field will overwrite the values of the others.

```cpp
int main()
{
  m.c = 0xFF; // set first 8 bits
  m.s = 0; // reset first 16 bits
}
```

The benefit of a `union`, in addition to efficient memory usage, is that it provides multiple ways of viewing the same memory location. For example, the following `union` has three data members that allow access to the same group of four bytes in multiple ways.

```cpp
union Mix
{
  char c[4];                  // 4 bytes
  struct { short hi, lo; } s; // 4 bytes
  int i;                      // 4 bytes
} m;
```

The integer field will access all four bytes at once. With the `struct`, two bytes can be viewed at a time, and by using the `char` array, each byte can be referenced individually.

```cpp
int main()
{
  // Set i = 11111111 00000000 11110000 00001111
  m.i = 0xFF00F00F;
  m.s.lo; // 11111111 00000000
  m.s.hi; //                   11110000 00001111
  m.c[3]; // 11111111
  m.c[2]; //          00000000
  m.c[1]; //                   11110000
  m.c[0]; //                            00001111
}
```

## Anonymous Union

A `union` type can be declared without a name for the type or the object. This is called an anonymous `union` and defines an unnamed object whose members can be accessed directly from the scope where the object is declared. Unlike regular `unions`, an anonymous `union` cannot contain methods or nonpublic members.

```cpp
int main()
{
  union { short s; }; // defines an unnamed union object
  s = 15;
}
```

An anonymous `union` that is declared globally must be made `static`.

```cpp
static union {};
```

## Example: Enum and Struct Together

```cpp
#include <iostream>
#include <string>
using namespace std;

enum class Status { Active, Inactive };

struct Student {
  string name;
  int year;
  Status status;
};

int main() {
  Student s{"Amina", 1, Status::Active};
  cout << s.name << " - year " << s.year;
}
```

## What You Learned

- `enum`/`enum class` define named constants.
- `struct` groups public data fields; classes default to private.
- `union` shares memory among members (use carefully).

## Exercises

1. Create an `enum class` for traffic light colors and print a message for one value. *(Hint: `if (c == Color::Red) ...`)*
2. Define a `struct Book` with title and pages, then create one object. *(Hint: `Book b{"C++", 200};`)*
3. Explain when you would choose a `struct` instead of a `union`. *(Hint: struct stores all fields; union shares one storage.)*
4. Define a `struct Student` with a name and a grade, then print the average of 3 students. *(Hint: keep them in an array or `vector`.)*
5. Show that only one `union` member holds a value at a time. *(Hint: write an `int`, then read it back as a `char`.)*
