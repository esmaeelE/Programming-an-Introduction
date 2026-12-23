# Arrays and Strings

![Arrays and Strings banner showing indexed array elements and character cells](images/banner-05.svg)

*Arrays store elements contiguously by index; strings build on character sequences to represent text.*

This chapter covers storing sequences of values with arrays and working with text using strings.

An array is a data structure used for storing a collection of values that all have the same data type.

## Array Declaration and Allocation

To declare an array, you start as you would a normal variable declaration, but in addition you append a set of square brackets following the array’s name. The brackets contain the number of elements in the array.

![Diagram showing array values and their indexes](images/fig-array-index.svg)

*Arrays store elements in order. Indexing starts at 0.*

```cpp
int myArray[3]; // integer array with 3 elements
```

The default values for these elements are the same as for variables—elements in global arrays are initialized to their default values and elements in local arrays remain uninitialized.

## Array Assignment

To assign values to the elements, you can reference them one at a time by placing the element’s index inside the square brackets, starting with zero.

```cpp
myArray[0] = 1;
myArray[1] = 2;
myArray[2] = 3;
```

Alternatively, you can assign values at the same time as the array is declared by enclosing the values in curly brackets. If the specified array length is larger than the number of values, the remaining values will be initialized to zero. The array length may optionally be left out to let the array size be decided by the number of values assigned.

```cpp
int myArray[3] = { 1, 2, 3 };
int myArray[] = { 1, 2, 3 };
```

Once the array elements are initialized, they can be accessed by referencing the index of the element you want.

```cpp
int x = myArray[0]; // 1
```

## Multidimensional Arrays

Arrays can be made multidimensional by adding more sets of square brackets. As with single-dimensional arrays, they can either be filled in one at a time or all at once during the declaration.

```cpp
int myArray[2][2] = { { 0, 1 }, { 2, 3 } };
myArray[0][0] = 0;
myArray[0][1] = 1;
```

The extra curly brackets are optional, but including them is good practice since it makes the code easier to understand.

```cpp
int myArray[2][2] = { 0, 1, 2, 3 }; // alternative
```

## Dynamic Arrays

Because the previous arrays use `static` (nondynamic) memory, their size must be known before execution. Therefore, the size needs to be a constant value. To create an array whose size is not known until runtime, use dynamic memory: allocate it with `new` and store the address in a pointer.

```cpp
int* p = new int[3]; // dynamically allocated array
```

In many expressions, an array name decays to a pointer to its first element. That means you can also access elements with pointer arithmetic: incrementing the pointer moves to the next element because pointer arithmetic is scaled by the element type's size.

```cpp
*(p+1) = 10; // p[1] = 10;
```

## Array Size

As with any pointer, it is possible to go past the end of an array and overwrite adjacent memory. Always avoid this: it causes [undefined behavior](glossary.md#undefined-behavior-ub), unexpected results, or crashes.

```cpp
int myArray[2] = { 1, 2 };
myArray[2] = 3; // error: out of bounds
```

To determine the length of a regular (statically allocated) array, you can use the `std::size` function.

```cpp
#include <iostream> // std::size
int main()
{
  int myArray[2] = { 1, 2 };
  int length = std::size(myArray); // 2
}
```

This [method](glossary.md#method) cannot be used for dynamically allocated arrays. The only way to determine the size of such an array is through the variable used in its allocation.

```cpp
int size = 3;
int* p = new int[size]; // dynamically allocated array
```

When you are done using a dynamic array, you must remember to delete it. This is done using the `delete` keyword with an appended set of square brackets.

```cpp
delete[] p; // release allocated array
p = nullptr; // mark pointer as unused
```

## Vector

A `vector` is a container `class` representing a resizable array. The element type of the `vector` is specified in angle brackets after the `class` name, because `vector` is a `template` `class`.

![Diagram comparing fixed array, growable vector, and string](images/fig-array-vector-string.svg)

*Use the right container: array for fixed size, vector for dynamic lists, string for text.*

```cpp
#include <vector> // std::vector
using namespace std;

int main()
{
  vector<int> myVector;
}
```

Vectors are preferable to dynamic arrays as they have a number of advantages, including the ability to grow and shrink automatically as needed. Vectors will also implicitly deallocate themselves when they go out of scope, so there is no need to manually delete them. The following example illustrates how to assign, change, and read elements of a `vector`.

```cpp
#include <vector>
#include <iostream>
using namespace std;

int main()
{
  vector<int> v;

  // Assign three elements with value two
  v.assign(3, 2); // [2, 2, 2]

  // Add 4 at last position
  v.push_back(4); // [2, 2, 2, 4]

  // Change first element
  v[0] = 1; // [1, 2, 2, 4]

  // Change second element (bound checked)
  v.at(2) = 3; // [1, 2, 3, 4]

  // Remove second element
  v.erase(v.begin()+1); // [1, 3, 4]

  // Remove last element
  v.pop_back(); // [1, 3]

  // Get vector length
  int len = v.size(); // 2

  // Print first and second elements
  cout << v.at(0) << v[1]; // "13"
}
```

## Example: Sum of Array Elements

```cpp
#include <iostream>
using namespace std;

int main() {
  int numbers[] = {3, 5, 2, 4};
  int sum = 0;

  for (int n : numbers) {
    sum += n;
  }

  cout << "Sum = " << sum; // "Sum = 14"
}
```

## Span (C++20)

`std::span` is a lightweight, non-owning view over a contiguous sequence (such as a C-style array or `std::vector`). It lets a function read or modify elements without copying the container and without taking a specific container type.

```cpp
#include <span>
#include <vector>
#include <iostream>
using namespace std;

void addOne(span<int> values) {
  for (int& v : values) { v += 1; }
}

int main() {
  int a[] = {1, 2, 3};
  vector<int> v = {4, 5};

  addOne(a); // works with C-style array
  addOne(v); // works with vector

  cout << a[0] << " " << v[0]; // "2 5"
}
```

Use `std::span<const T>` when the function should only read the elements.

## Strings

![Figure showing a std::string object pointing to its character buffer, with size and capacity](images/fig-strings.svg)

*A `std::string` owns a character buffer and tracks its size, so you can work with text without manual memory management.*

The `string` `class` in C++ is used to store text. Before a `string` can be declared, the `<string>` header must be included. The standard `namespace` can also be used since the `string` `class` is part of that `namespace`.

```cpp
#include <string>
using namespace std;
```

Strings can then be declared like any other data type. To assign a `string` value to a `string` variable, delimit the literals by double quotes and assign them to the variable. The initial value can also be assigned through either direct or uniform initialization at the same time as the `string` is declared.

```cpp
string h = "Hello";
string w ("Hi"); // direct initialization
string u {"Hey"}; // uniform initialization
```

## String Combining

The plus sign, known as the concatenation operator (`+`) in this context, is used to combine two strings. It has an accompanying assignment operator (`+=`) to append a `string`.

```cpp
string a = "Hello";
string b = "World";
string c = a + " " + b; // "Hello World"
a += b; // "HelloWorld"
```

The concatenation operator will work as long as one of the strings it operates on is a C++ `string`. A `string` literal is by default a C-style `string`, which consists of an array of `char` elements. The letter `s` can be appended to a `string` literal to instead treat it as the `std::string` type.

```cpp
string d = "Hello" + "World"; // error, no C++ string
string e = "Hello" + "World"s; // ok
string f = e + "Again"; // ok
```

String literals will also be implicitly combined if the plus sign is left off.

```cpp
string g = "Hel" "lo"; // ok
```

## Escape Characters

A backslash notation is used to write special characters, such as the newline character `\n`.

```cpp
string s = "Hello\nWorld";
```

These special characters are called escape characters, and they are described in the following table.

| Character | Meaning | Character | Meaning |
|---|---|---|---|
| `\n` | Newline | `\f` | Form feed |
| `\t` | Horizontal tab | `\a` | Alert sound |
| `\v` | Vertical tab | `\'` | Single quote |
| `\b` | Backspace | `\"` | Double quote |
| `\r` | Carriage return | `\\` | Backslash |
| `\0` | Null character |  |  |

Additionally, any one of the 128 ASCII characters can be expressed by writing a backslash followed by the ASCII code for that character, represented as either an octal or hexadecimal number.

```cpp
string oct = "\053"; // octal '+'
string hex = "\x02B"; // hexadecimal '+'
```

As of C++11, escape characters can be ignored by adding an `R` before the string literal, along with a set of parentheses within the double quotes. This is called a raw `string` literal and can be used, for instance, to make file paths more readable.

```cpp
string escaped = "c:\\Windows\\System32\\cmd.exe";
string raw = R"(c:\Windows\System32\cmd.exe)";
```

## String Compare

To compare two strings, use the equal-to operator (`==`). This compares the string contents, not the memory addresses as happens with C strings.

```cpp
string s = "Hello";
bool b = (s == "Hello"); // true
```

## String Functions

The `string` `class` has many functions. Among the most useful ones are the `length` and `size` functions, which both return the number of characters in the `string`. Their return type is `size_t`, an unsigned data type used to hold the size of an object. It is an [alias](glossary.md#alias-type-alias) for one of the built-in data types, but which one depends on the compiler. The alias is defined in the `cstddef` standard library header, which is included through `iostream`.

```cpp
string s = "Hello";
size_t i = s.length(); // 5, length of string
i = s.size(); // 5, same as length()
```

Another useful function is `substr` (substring). Its first parameter is the position to start from, and the second is the number of characters to return.

```cpp
s.substr(0,2); // "He"
```

A single character from a `string` can also be extracted or changed by using the array notation.

```cpp
char c = s[0]; // 'H'
```

## String Encodings

A `string` enclosed within double quotes produces an array of the `char` type, which can only hold 256 unique symbols. To support larger character sets, the wide character type `wchar_t` is provided. Its size can vary between compilers so it is not platform-independent. String literals of this type are created by prepending a capital `L` to the literal. The resulting array can be stored using the `wstring` `class`. This `class` works like the basic `string` `class` but uses the `wchar_t` character type instead.

```cpp
wstring s1 = L"Hello";
wchar_t *s2 = L"Hello"; // C-style string
```

Fixed-size character types were introduced in C++11, namely, `char16_t` and `char32_t`. These types provide definite representations of the UTF-16 and UTF-32 encodings, respectively. UTF-16 `string` literals are prefixed with `u` and can be stored using the `u16string` `class`. Likewise, UTF-32 `string` literals are prefixed with `U` and are stored in the `u32string` `class`. The prefix `u8` was also added to represent a UTF-8-encoded `string` literal. A `string` consisting of UTF-8 literals can be stored in the `u8string` type added in C++20.

```cpp
string s3 = "Compiler-defined encoding";
u8string s4 = u8"UTF-8 string";
u16string s5 = u"UTF-16 string";
u32string s6 = U"UTF-32 string";
```

Specific Unicode characters can be inserted into a `string` literal using the escape character `\u` followed by a hexadecimal number representing the character.

```cpp
u8string s7 = u8"Asterisk: \u002A"; // "Asterisk: *"
```

## String Formatting

C++20 introduced `std::format` as a [type-safe](glossary.md#type-safety) way to format strings, as an alternative to legacy C-style formatting such as the `printf` family. The first argument is the format string. Curly braces (`{}`) are replaced by successive arguments.

```cpp
#include <format>
#include <string>
using namespace std;

// "1 plus 2 equals 3"
string f = std::format("1 plus 2 equals {}", 1+2);
```

> Note: `std::format` requires C++20 library support. If your compiler is new but your standard library is older, you may need to update the toolchain.

The curly braces can include an index to specify which argument will be used.

```cpp
#include <format>
#include <string>
using namespace std;

// "5 is more than zero"
string f = std::format("{1} is more than {0}", "zero", 5);
```

## What You Learned

- Arrays store multiple values of the same type in contiguous memory.
- `std::vector` is a flexible, resizable array.
- `std::string` makes text handling easier than raw character arrays.
- `std::span` provides a non-owning view over contiguous elements.

## Exercises

1. Create an array of 5 integers and print the largest value. *(Hint: loop and keep a `max` variable.)*
2. Make a `std::vector<string>` of 3 names and print them with a loop. *(Hint: range-based `for`.)*
3. Write a program that joins first and last name into one string. *(Example: `"Amina" + " " + "Ali"`.)*
4. Reverse an array of 5 integers in place. *(Expected: `{1,2,3,4,5}` becomes `{5,4,3,2,1}`.)*
5. Count how many times a character occurs in a string. *(Example: `"banana"` and `'a'` gives `3`.)*
