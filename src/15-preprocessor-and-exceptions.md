# Preprocessor and Exception Handling

![Preprocessor and Exception Handling banner showing macro expansion and a try/catch flow](images/banner-15.svg)

*The preprocessor transforms source before compilation; exceptions signal errors that can be caught and handled.*

This chapter covers preprocessor directives and structured error handling with exceptions.

![Pipeline from source file through preprocessor, compiler, and linker to an executable](images/fig-build-pipeline.svg)

*The preprocessor is the first stage of the build.*

The preprocessor is a text-substitution step that runs before compilation. It modifies the source according to preprocessor directives in the file. Directives start with a hash sign (`#`), must appear as the first non-whitespace character on a line, and do not end with a semicolon. The following table lists the main C++ preprocessor directives.

![Diagram showing try, throw, and catch flow](images/fig-exception-flow.svg)

*Exceptions separate normal code from error-handling code.*

| Directive | Description |
|---|---|
| `#include` | File include |
| `#define` | Macro definition |
| `#undef` | Macro undefined |
| `#ifdef` | If macro defined |
| `#ifndef` | If macro not defined |
| `#if` | If |
| `#elif` | Else if |
| `#else` | Else |
| `#endif` | End if |
| `#line` | Set line number |
| `#error` | Abort compilation |
| `#pragma` | Set compiler option |

## Including Source Files

The `#include` directive inserts the contents of a file into the current source file. Its most common use is to include header files, both user-defined and library ones. Library header files are enclosed between angle brackets (`<>`). This tells the preprocessor to search for the header in the default directory where it is configured to look for standard header files.

```cpp
#include <iostream> // search library directory
```

Header files that you create for your own program are enclosed within double quotes (`""`). The preprocessor will then search for the file in the same directory as the current file. If the header is not found there, the preprocessor will search in the directories where it has been configured to look for header files, and after that it will look in the default folder for standard header files.

```cpp
#include "MyFile.h" // search current, configured and default
```

The double-quoted form can also be used to specify an absolute or relative path to the file, although hard-coded absolute paths are discouraged because they are not portable.

```cpp
#include "C:\MyFile.h"  // Windows absolute path (non-portable)
#include "../MyFile.h"  // relative/portable path
```

## Define

Another important directive is `#define`, which is used to create compile-time constants, also called macros. After this directive, the name of the constant is specified, followed by what it will be replaced with.

```cpp
#define PI 3.14 // macro definition
```

The preprocessor will replace any occurrences of this constant with whatever follows in its definition, up to the end of the line.

```cpp
double d = PI; // d = 3.14
```

By convention, macros are named using uppercase letters with each word separated by an underscore. That way they are easy to spot when reading the source code.

## Undefine

A `#define` directive should not directly override a previously defined macro; doing so produces a compiler warning. To change a macro, undefine it first with `#undef`. Undefining a macro that is not currently defined does not generate a warning.

```cpp
#undef PI // undefine
#undef PI // allowed
```

## Predefined Macros

There are a number of macros that are predefined by the compiler. To distinguish them from user-defined macros, their names typically begin and end with two underscores. The following table lists some of the more useful predefined macros.

| Directive | Description |
|---|---|
| `__FILE__` | Name and path of the current source file |
| `__LINE__` | Current line number |
| `__DATE__` | Compilation date in `MMM DD YYYY` format |
| `__TIME__` | Compilation time in `HH:MM:SS` format |
| `__func__` | Name of the current function (C++11) |

A common use for predefined macros is to provide debugging information. To give an example, the following error message includes the file name and line number where the message occurs.

```cpp
cout << "Error in " << __FILE__ << " at line " << __LINE__;
```

## Macro Functions

Macros can be made to take arguments. This allows them to define compile-time functions. For example, the following macro function gives the square of its argument.

```cpp
#define SQUARE(x) ((x)*(x))
```

The macro function is called as if it were a regular C++ function. Remember that for this kind of function to work, the arguments must be known at compile time.

```cpp
int x = SQUARE(2); // 4
```

Note the extra parentheses in the macro definition. They are used to avoid problems with operator precedence. Without the parentheses, the following example would give an incorrect result, as the multiplication would then be carried out before the addition.

```cpp
#define SQUARE(x) x*x

int main()
{
  int x = SQUARE(1+1); // 1+1*1+1 = 3
}
```

To break a macro function across several lines, you use the backslash character. This will escape the newline character that marks the end of a preprocessor directive. For this to work, there must not be any whitespace after the backslash.

```cpp
#define MAX(a, b) \
(a) > (b) ? (a) : (b)
```

Although macros can be powerful, they tend to make the code more difficult to read and debug. Macros should therefore only be used when they are absolutely necessary and should always be kept short. C++ code—such as constant variables, `enum` `classes`, and `constexpr` functions—can often accomplish the same goal more efficiently and safely than `#define` directives can.

```cpp
#define DEBUG 0
const bool debug = 0;

#define FORWARD 1
#define STOP 0
#define BACKWARD -1
enum class dir { forward = 1, stop = 0, backward = -1 };

#define MAX(a, b) (a) > (b) ? (a) : (b)
constexpr int max(int a, int b) { return a > b ? a : b; }
```

## Conditional Compilation

The directives used for conditional compilation can include or exclude part of the source code if a certain condition is met. First, there are the `#if` and `#endif` directives, which specify a section of code that will be included only if the condition after the `#if` directive is true. This condition must evaluate to a constant expression.

```cpp
#define DEBUG_LEVEL 3

#if DEBUG_LEVEL > 2
// ...
#endif
```

As with the C++ `if` statement, any number of `#elif` (else if) directives and one final `#else` directive can be included.

```cpp
#if DEBUG_LEVEL > 2
// ...
#elif DEBUG_LEVEL == 2
// ...
#else
// ...
#endif
```

Conditional compilation also provides a useful means of temporarily commenting out large blocks of code for testing purposes. This often cannot be done with regular multiline comments, since they cannot be nested.

```cpp
#if 0
/* Removed from compilation */
#endif
```

## Compile if Defined

Sometimes, a section of code should be compiled only if a certain macro has been defined, irrespective of its value. For this purpose, two special operators can be used: `defined` and `!defined` (not defined).

```cpp
#define DEBUG

#if defined DEBUG
// ...
#elif !defined DEBUG
// ...
#endif
```

The same effect can also be achieved using the directives `#ifdef` and `#ifndef`, respectively. For instance, the `#ifdef` section is compiled only if the specified macro has been previously defined. A macro is considered defined even if it has not been given a value.

```cpp
#ifdef DEBUG
// ...
#endif

#ifndef DEBUG
// ...
#endif
```

## Error

When the `#error` directive is encountered, the compilation is aborted. This directive can be useful to determine whether a certain line of code is being compiled. It can optionally take a parameter that specifies the description of the generated compilation error.

```cpp
#error Compilation aborted
```

## Line

A less commonly used directive is `#line`, which can change the line number that is displayed when an error occurs during compilation. Following this directive, the line numbering proceeds as usual, increasing by one for each successive line. The directive can take an optional `string` parameter that sets the file name that will be shown when an error occurs.

```cpp
#line 5 "myapp.cpp"
```

## Pragma

The last standard directive is `#pragma`, or pragmatic information. This directive is used to specify options to the compiler, and as such, they are vendor-specific. For example, `#pragma` message can be used with many compilers to output a `string` to the build window. Another common argument for this directive is `warning`, which changes how the compiler handles warnings.

```cpp
// Show compiler message
#pragma message("Hello Compiler")

// Disable warning 4507
#pragma warning(disable : 4507)
```

## Attributes

A standardized syntax was introduced in C++11 for providing compiler-specific information in the source code, so-called attributes. Attributes are placed within double square brackets and may, depending on the attribute, be applied to any code entities. To give an example, a standard attribute added in C++14 is `[[deprecated]]`, which indicates that the use of a code entity has become discouraged.

```cpp
// Mark as deprecated
[[deprecated]] void foo() {}
```

This attribute allows the compiler to emit a warning whenever such an entity is used. A message can be included in this warning to describe why the entity has been deprecated.

```cpp
[[deprecated("foo() is unsafe, use bar() instead")]]
void foo() {}
```

Another example is the `[[noreturn]]` attribute, which tells the compiler that a function will not return to the calling function. This may be the case for functions that loop forever, throw exceptions, or exit the application.

```cpp
#include <cstdlib>

[[noreturn]] void f()
{
  exit(0); // terminate program
}
```

The compiler may use this attribute to make optimizations and to provide a warning that any statement following a call to this function will be unreachable.

## Exception Handling

![Figure showing a throw inside try transferring control to a matching catch handler](images/fig-exceptions.svg)

*When code throws, the stack unwinds until a matching `catch` handles the error; RAII objects clean up along the way.*

Exception handling allows developers to deal with unexpected situations that may occur in a program.

## Throwing Exceptions

When a function encounters a situation it cannot recover from, it can throw an exception to signal failure. Use the `throw` keyword followed by a value that represents the error. When a `throw` is executed, the function stops and the exception propagates up the call stack until it is caught by a `try-catch` statement.

```cpp
double divide(double x, double y)
{
  if (y == 0) throw 0;
  return x / y;
}
```

## Try-Catch Statement

The `try-catch` statement consists of a `try` block containing code that may cause exceptions and one or more `catch` clauses to handle them. In the previous case, an integer is thrown so a `catch` block needs to be included that handles this type of exception. The thrown exception is passed as an argument to this exception handler, where it can be used to determine what has gone wrong with the function. After the exception is handled, execution continues after the `try-catch` statement—not after the `throw`.

```cpp
try {
  divide(10, 0);
}
catch (const int& e) {
  cout << "Error code: " << e;
}
```

An exception handler can catch a thrown expression by value, by reference, or by pointer.

![Diagram of stack frames being unwound until a catch block handles the exception](images/fig-stack-unwind.svg)

*Frames above the handler are destroyed as the exception travels up.* However, catching by value should be avoided since this causes an extra copy to be made. Catching by `const` reference is generally preferable. If the code in the `try` block can throw more types of exceptions, then more `catch` clauses need to be added to handle them as well. Remember that only the handler that matches the thrown expression will be executed, and the handlers are tried in the order they appear in the code.

```cpp
catch (const char& e) {
  cout << "Error char: " << e;
}
```

To catch all types of exceptions, an ellipsis (`...`) can be used as the parameter of `catch`. This default handler must be placed as the last `catch` statement since no handler placed after it will ever be executed.

```cpp
catch (...) { cout << "Error"; }
```

## Rethrowing Exceptions

If an exception handler cannot recover from an exception, it can be rethrown by using the `throw` keyword with no argument specified. This will pass the exception up the call stack until another `try-catch` block is encountered. Be careful, however, because if an exception is never caught, the program will terminate with a runtime error.

```cpp
int main()
{
  try {
    try { throw 0; }
    catch (...) { throw; } // rethrow exception
  }
  catch (...) { throw; } // runtime error
}
```

## Noexcept Specifier

The `noexcept` specifier indicates that a function is intended not to throw any exceptions. The main benefit of using `noexcept` is that it enables certain compiler optimizations, because the specifier allows the program to terminate without unwinding the call stack if for any reason an exception still occurs.

```cpp
void foo() noexcept {} // must not throw exceptions
void bar() {} // may throw exceptions
```

Since C++11, the `noexcept` specifier may also be used as a compile-time operator to check if a function is declared to not throw any exceptions. As of C++17, the exception specification has become a part of the type system, so the `noexcept` property needs to be included when binding a function pointer to such a function.

```cpp
void (*pFunc)() noexcept = foo; // function pointer
pFunc(); // call function through pointer
cout << noexcept(pFunc); // "1" (true)
```

In this example, `pFunc` is a pointer to a function that takes zero arguments and returns `void`.

## Exception Class

As previously mentioned, any data type can be thrown in C++. However, the standard library does provide a base `class` called `exception`, which is specifically designed to be thrown. More specific exceptions can be created by deriving from this base `class` or from other exception `classes` available in the standard library. The `exception` class is defined in the `exception` header file and is located under the `std` `namespace`. The base `class` itself cannot carry a message; commonly used derived classes such as `runtime_error`, defined in the `stdexcept` header, can be constructed with a `string` that becomes the exception’s description.

```cpp
#include <stdexcept>
using namespace std;

void makeError()
{
  throw runtime_error("My Error Description");
}
```

When catching this exception, the object’s `what` function can be used to retrieve the description.

```cpp
try {
  makeError();
}
catch (const exception& e) {
  cout << e.what(); // "My Error Description"
}
```
## What You Learned

- The preprocessor handles directives like `#include` and `#define` before compilation.
- Exceptions let you report and handle runtime errors with `try`, `throw`, and `catch`.
- Use exceptions for exceptional cases; keep error handling clear.

## Exercises

1. Write a program that throws an exception when a number is negative. *(Hint: `throw runtime_error(...)`.)*
2. Catch the exception and print a friendly error message. *(Hint: `catch (const exception& e)`.)*
3. Create a simple `#define` constant and print its value. *(Hint: `#define PI 3.14`.)*
4. Use `#ifdef DEBUG` to print a message only when a macro is defined. *(Hint: define `DEBUG` at the top of the file.)*
5. Write a macro `SQUARE(x)` and test it with `SQUARE(5)`. *(Expected: `25`; then try `SQUARE(1 + 2)` and explain the result.)*
