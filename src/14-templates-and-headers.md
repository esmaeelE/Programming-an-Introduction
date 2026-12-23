# Templates and Headers

![Templates and Headers banner showing a template producing typed instances and a header/source split](images/banner-14.svg)

*Templates generate type-safe code from a pattern; headers declare interfaces shared across source files.*

This chapter covers generic programming with `templates` and organizing code across header/source files.

Templates provide a way to make a `class`, function, or variable operate with different data types without having to rewrite the code for each type.

![Diagram showing one template generating versions for different types](images/fig-template.svg)

*A template is one pattern that the compiler can use for many types.*

## Function Templates

This example shows a function that swaps two integer arguments.

```cpp
void swap(int& a, int& b)
{
  int tmp = a;
  a = b;
  b = tmp;
}
```

To turn this function into a function `template` that works with any type, first add a `template` parameter declaration before the function. The declaration includes the `template` keyword followed by `typename` and the name of the `template` type parameter, all enclosed in angle brackets. The parameter name can be anything, but `T` is a common convention.

```cpp
template<typename T>
```

Alternatively, the keyword `class` can be used instead of `typename`. They are equivalent in this context.

```cpp
template<class T>
```

The second step in creating a function `template` is to replace the data type that will be made generic with the `template` type parameter.

```cpp
template<class T>
void swap(T& a, T& b)
{
  T tmp = a;
  a = b;
  b = tmp;
}
```

## Calling Function Templates

The function `template` is now complete. To use it, you can call `swap` as if it were a regular function, but with the desired `template` argument specified in angle brackets before the function arguments. Behind the scenes, the compiler will [instantiate](glossary.md#template-instantiation) a new function with this `template` parameter filled in, and it is this generated function that will be called from this line.

![Diagram of one template generating int, double, and string versions of a function](images/fig-template-instantiation.svg)

*The compiler writes a real function for each type you use.*

```cpp
int a = 1, b = 2;
swap<int>(a, b); // calls int version of swap
```

Every time the function `template` is called with a new type, the compiler will instantiate another function using the `template`.

```cpp
bool c = true, d = false;
swap<bool>(c, d); // calls bool version of swap
```

In this example, the `swap` function `template` can also be called without specifying the `template` argument, because the compiler can deduce it from the function arguments. When deduction is not possible—or when you need to force a specific instantiation—specify the `template` argument explicitly in angle brackets.

```cpp
int e = 1, f = 2;
swap(e, f); // calls int version of swap
```

## Multiple Template Parameters

Templates can be defined to accept more than one `template` parameter by adding them between the angle brackets separated by commas.

```cpp
template<class T, class U>
void swap(T& a, U& b)
{
  T tmp = a;
  a = b;
  b = tmp;
}
```

The second `template` parameter in this example allows `swap` to be called with two arguments of different types.

```cpp
int main()
{
  int a = 1;
  long b = 2;
  swap<int, long>(a, b);
  swap(a, b); // alternative
}
```

## Class Templates

Class `templates` allow `class` members to use `template` parameters as types. They are created in the same way as function `templates`.

```cpp
template<class T>
class MyBox
{
public:
  T a, b;
  MyBox(const T& x, const T& y) : a(x), b(y) {}
};
```

The compiler can deduce the `template` type parameters if they are based on the arguments passed to a constructor of the `class`.

```cpp
int main()
{
  // Without type deduction
  MyBox<int> box(1, 2); // MyBox<int>

  // With type deduction
  MyBox box(2.1, 3.2); // MyBox<double>
}
```

Another point to remember when using `class` `templates` is that if a method is defined outside of the `class` `template`, that definition must also be preceded by the `template` declaration.

```cpp
template<class T>
class MyBox
{
public:
  T a, b;
  void swap();
};
template<class T>
void MyBox<T>::swap()
{
  T tmp = a;
  a = b;
  b = tmp;
}
```

Notice that the `template` parameter is included in the `swap` `template` function definition after the `class` name qualifier. This specifies that the function’s `template` parameter is the same as the `template` parameter of the `class`.

## Non-type Parameters

In addition to type parameters, both `class` and function `templates` can also have regular function-like parameters. As an example, the unsigned `int` `template` parameter is used to specify the size of an array.

```cpp
template<class T, unsigned int N>
class MyBox
{
public:
  T store[N];
};
```

When this `class` `template` is instantiated, both a type and an integer have to be included.

```cpp
MyBox<int, 5> box;
```

## Default Types and Values

Class and function `template` parameters can be given default values and types.

```cpp
template<class T = int, int N = 5>
```

To use these defaults, leave the angle brackets empty when instantiating the `class` `template`.

```cpp
MyBox<> box;
```

## Class Template Specialization

If there is a need to define a different implementation for a `template` when a specific type is passed as the `template` parameter, a `template` [specialization](glossary.md#template-specialization) can be declared. For example, in the following `class` `template`, there is a `print` method that outputs the value of a `class` `template` field.

```cpp
#include <iostream>

template<class T>
class MyBox
{
public:
  T a;
  void print() { std::cout << a; }
};
```

When the `template` parameter is a `bool`, the method should print out “true” or “false” instead of “1” or “0”. One way to do this is to create a `class` `template` specialization. A reimplementation of the `class` `template` is then created where the `template` parameter list is empty. Instead, a `bool` specialization parameter is placed after the `class` `template`’s name, and this data type is used instead of the `template` parameter throughout the implementation.

```cpp
template<> class MyBox<bool>
{
public:
  bool a;
  void print() { std::cout << (a ? "true" : "false"); }
};
```

When this `class` `template` is instantiated with a `bool` `template` type, this `template` specialization will be used instead of the standard one.

```cpp
int main()
{
  MyBox<bool> box { true };
  box.print(); // "true"
}
```

There is no inheritance of members from the standard `template` to the specialized `template`. The whole `class` will have to be redefined.

## Function Template Specialization

Since only one method differs between the `templates` in the previous example, a better alternative is to create a function `template` specialization. This kind of specialization looks similar to the `class` `template` specialization, but it applies to a single function instead of the whole `class`.

```cpp
#include <iostream>

template<class T>
class MyBox
{
public:
  T a;
  template<class U> void print() {
    std::cout << a;
  }
};

template<> template<>
void MyBox<bool>::print<bool>() {
  std::cout << (a ? "true" : "false");
}
```

This way, only the `print` method has to be redefined and not the whole `class`. As with a `class` `template` specialization, the function specialization is defined outside the `class`.

```cpp
int main()
{
  MyBox<bool> box = { true };
  box.print<bool>(); // "true"
}
```

Notice that the `template` parameter has to be specified when the specialized function is invoked. This is not the case with the `class` `template` specialization.

## Variable Templates

In addition to function and `class` `templates`, C++14 allows variables to be templated. This is achieved using the regular `template` syntax.

```cpp
template<class T>
constexpr T pi = T(3.1415926535897932384626433L);
```

Together with the `constexpr` specifier, this `template` allows the value of the variable to be computed at compile time for a given type, without having to cast the value.

```cpp
int i = pi<int>; // 3
float f = pi<float>; // 3.14...
```

## Variadic Templates

C++11 allows `template` definitions to take a variable number of type arguments. To illustrate, consider the following function, which returns the sum of any number of `int` values passed to it.

```cpp
#include <iostream>
#include <initializer_list>
using namespace std;
int sum(initializer_list<int> numbers)
{
  int total = 0;
  for (auto& i : numbers) { total += i; }
  return total;
}
```

The `initializer_list` type indicates that the function accepts a brace-enclosed list as its argument, so the function must be called in this manner.

```cpp
int main()
{
  cout << sum({ 1, 2, 3 }); // "6"
}
```

The next example changes this function into a variadic `template` function. Such a function is traversed recursively rather than iteratively, so once the first argument has been handled, the function calls itself with the remaining arguments. The variadic `template` parameter is specified using the ellipsis (`...`), followed by a name. This defines a so-called parameter pack. The parameter pack is bound to a parameter in the function (... rest) and then unpacked into separate arguments (rest ...) when the function calls itself recursively.

```cpp
int sum() { return 0; } // end condition

template<class T0, class ... Ts>
decltype(auto) sum(T0 first, Ts ... rest)
{
  return first + sum(rest ...);
}
```

This variadic `template` function can be called as a regular function, with any number of arguments. In contrast to the previously defined variadic function, this `template` function accepts arguments of any type.

```cpp
int main()
{
  cout << sum(1, 1.5, true); // "3.5"
}
```

## Fold Expressions

C++17 introduced fold expressions, which make it possible to apply a binary operator to all elements of a parameter pack in one statement. This allows the previous variadic `template` function to be written more concisely and without the use of recursion.

```cpp
template<class... T>
decltype(auto) sum(T... args)
{
  // Unpacks to: a1 + (a2 + (a3 + a4))...
  return (args + ...);
}
```

A unary right fold is performed here in the `return` statement, expanding the parameter pack starting from the left and applying the binary operator to all arguments before returning the result. Parameter packs may also be unpacked from right to left, by placing the ellipsis to the left of the parameter pack, as shown in the following example using the subtraction operator.

```cpp
#include <iostream>
using namespace std;

template<class... T>
decltype(auto) difference(T... args)
{
  // Unpacks to: ...(a1 - a2) - a3
  return (... - args);
}

int main()
{
  cout << difference(5, 2, 1); // "2" (5-2-1)
}
```

## Concepts

A [concept](glossary.md#concept) is a named set of constraints that limit what `template` arguments may be used with a `template`. They were introduced in C++20 to allow `template` arguments to be type-checked at compile time. The following example defines a concept named `MyIntegral` which requires the type to be convertible to a whole number type. The `std::is_integral_v` variable `template` used here is part of the standard library, and it is evaluated as true if `T` is an integral type.

```cpp
#include <concepts>
#include <type_traits>
// Concept declaration
template <class T>
concept MyIntegral = std::is_integral_v<T>;
```

This concept can be applied to constrain `template` arguments, such as for the following function `template`. Any `template` argument used to initialize this function `template` must satisfy the requirement of the concept, or else the compilation will fail.

```cpp
template<MyIntegral T>
bool is_positive(T a)
{
  return a > 0;
}

int main()
{
  is_positive(5); // ok, int satisfies MyIntegral
  is_positive("Hi"); // error, string does not satisfy MyIntegral
}
```

The standard library includes a number of predefined `concepts` that should be used in favor of user-defined ones whenever possible. In this example, the standard concept `std::integral` performs the same function as “`MyIntegral`,” so the preceding function `template` can be redefined as follows.

```cpp
#include <concepts>
template<std::integral T>
bool is_positive(T a)
{
  return a > 0;
}
```

There are two ways to express a concept. The first way is in the form of a conditional expression, which was the form used for the integral concept defined earlier. The following example makes use of the integral concept and also adds a second constraint to make sure the type is signed and not unsigned. This constraint makes use of the fact that constructing an unsigned type with a negative value returns a positive value, because the unsigned type cannot represent the negative value.

```cpp
#include <concepts>

template <class T>
concept Signed_Integral = std::integral<T> && T{-1} < T{0};
```

The second way to define a concept is to use a requires clause. This clause defines objects of the types to be tested and then a list of one or more constraints. Each constraint consists of an expression in curly brackets followed by a requirement on the result type. If all constraints are true, the compiler will allow the type. For instance, the following concept declares that the type must implement both the equal to and not equal to operators and that the result of these operations must be convertible to a `bool`.

```cpp
#include <concepts>

template<class T>
concept Equal = requires(T a, T b)
{
  { a == b } -> std::convertible_to<bool>;
  { a != b } -> std::convertible_to<bool>;
};

template<Equal T>
bool areEqual(T x, T y)
{
  return x == y;
}

int main()
{
  areEqual(1, 1); // true
}
```

## Abbreviated Function Templates

Function `templates` can be abbreviated as of C++20 by using the `auto` placeholder type. When `auto` appears in the parameter list, the function automatically becomes a function `template` and the `auto` parameter becomes its `template` parameter. Applying a concept to such a function is done by adding the name of the concept before the type in the parameter list.

```cpp
#include <concepts>
bool is_positive(std::integral auto a)
{
  return a > 0;
}
int main()
{
  is_positive(2); // calls int version
  is_positive(3L); // calls long version
}
```

## Template Lambdas

With C++14, generic lambdas were introduced, which meant that parameters declared as `auto` became `template` parameters. The following example defines a generic lambda that returns the size of a `vector`.

```cpp
#include <iostream>
#include <vector>
using namespace std;
int main()
{
  vector<int> v { 1, 2, 3 };
  auto get_size = [](const auto& v) { return size(v); };
  cout << get_size(v); // 3
}
```

It would be preferable to restrict this lambda to only work with `vector` types. This ability was added in C++20 by allowing full use of `template` parameters in lambdas.

```cpp
auto get_size = []<typename T>(const vector<T>& v) {
  return size(v);
};
```

## Headers

![Figure showing a header included by source files, with an include guard](images/fig-headers.svg)

*A header exposes declarations; source files include it and provide definitions, while an [include guard](glossary.md#header-guard--pragma-once) prevents double inclusion.*

As a project grows, code is usually split across several source files. When that happens, the interface and implementation are generally separated. The interface is placed in a header file, which commonly has the same name as the source file and a `.h` file extension. This header file contains forward declarations for the source file entities that need to be accessible to other compilation units in the project. A compilation unit consists of a source file (`.cpp`) and any included header files (`.h` or `.hpp`).

## Why Use Headers

C++ requires everything to be declared before it can be used. It is not enough to compile the source files in the same project. For example, if a function is placed in `MyFunc.cpp`, and a second file named `MyApp.cpp` in the same project tries to call it, the compiler will report that it cannot find the function.

```cpp
// MyFunc.cpp
void myFunc() {}

// MyApp.cpp
int main()
{
  myFunc(); // error: myFunc identifier not found
}
```

To make this work, the function’s prototype has to be included in `MyApp.cpp`.

```cpp
// MyApp.cpp
void myFunc(); // prototype

int main()
{
  myFunc(); // ok
}
```

## Using Headers

This can be made more convenient if the prototype is placed in a header file named `MyFunc.h`, and this header is included in `MyApp.cpp` through the use of the `#include` directive. This way, if any changes are made to `MyFunc.cpp` or `MyFunc.h`, there is no need to update the prototypes in `MyApp.cpp`. Furthermore, any source file that wants to use the shared code in `MyFunc.cpp` can include this one header.

```cpp
// MyFunc.h
void myFunc(); // prototype

// MyApp.cpp
#include "MyFunc.h"
```

## What to Include in Headers

As far as the compiler is concerned, there is no difference between a header file and a source file. The distinction is only conceptual. The key idea is that the header should contain the interface of the implementation file—that is, the code that other source files will need to use. This may include, for instance, shared constants, macros, and type aliases. Headers should not include `using` `namespace` directives, because that would force the `namespace` inclusion upon everyone using the header.

```cpp
// MyApp.h - Interface
#define DEBUG 0
const double E = 2.72;
using ulong = unsigned long;
```

As already mentioned, the header can contain prototypes of the shared functions defined in the source file.

```cpp
void myFunc(); // prototype
```

Additionally, shared `classes` are typically specified in the header, while their methods are implemented in the source file.

```cpp
// MyApp.h
class MyClass
{
public:
  void myMethod();
};

// MyApp.cpp
void MyClass::myMethod() {}
```

As with functions, it is necessary to forward declare global variables before they can be referenced in a compilation unit outside the one containing their definition. This is done by placing the shared variable in the header and marking it with the keyword `extern`. This keyword indicates that the variable is initialized in another compilation unit. Functions are `extern` by default, so function prototypes do not need to include this specifier. Remember that global variables and functions may be declared externally multiple times in a program, but they may be defined only once.

```cpp
// MyApp.h
extern int myGlobal;

// MyApp.cpp
int myGlobal = 0;
```

Avoid shared global variables. As a program grows, the more difficult it is to keep track of which functions access and modify these variables. The preferred approach is to pass variables to functions only as needed, minimizing the scope of those variables. The header should not include any executable statements, with two exceptions. First, if a shared `class` method or global function is declared as `inline`, that function must be defined in the header. Otherwise, calling the `inline` function from another source file will give an unresolved external error. The `inline` modifier suppresses the single definition rule that normally applies to code entities.

```cpp
// MyApp.h
inline void inlineFunc() {}

class MyClass
{
public:
  void inlineMethod() {}
};
```

The second exception is shared `templates`. When the compiler encounters a `template` instantiation, it needs the template's implementation so it can generate code for the chosen type arguments. For that reason, template declarations and definitions are usually placed together in a header file.

```cpp
// MyApp.h
template<class T>
class MyTemp { /* ... */ };

// MyApp.cpp
MyTemp<int> o;
```

Instantiating a `template` with the same type in many compilation units leads to significant redundant work done by the compiler and linker. To prevent this, C++11 introduced `extern` `template` declarations. A `template` instantiation marked as `extern` signals to the compiler not to instantiate the `template` in this compilation unit.

```cpp
// MyApp.cpp
MyTemp<int> b; // instantiation is done here

// MyFunc.cpp
extern MyTemp<int> a; // suppress redundant instantiation
```

If a header requires other headers, it is common to include those files as well, to make the header stand-alone. This ensures that everything needed is included in the correct order, solving potential dependency problems for every source file that requires the header.

```cpp
// MyApp.h
#include <stddef.h> // include size_t
void mySize(std::size_t);
```

Since headers mainly contain declarations, any extra headers included should not affect the size of the program, although they may slow down compilation.

## Inline Variables

As of C++17, variables may be specified as `inline`, in addition to functions and methods. This allows constant and `static` variables to be defined in a header file, because the `inline` modifier removes the single definition rule that would normally prevent this. Once an `inline` variable has been defined, all compilation units referencing that header will use the same definition.

```cpp
// MyApp.h
struct MyStruct
{
  static const int a;
  inline static const int b = 10; // alternative
};
inline const int MyStruct::a = 10;
```

The `constexpr` keyword implies `inline`, so a variable declared as `constexpr` may also be initialized in a header file. However, such a variable must be initialized to a compile-time constant.

```cpp
struct MyStruct {
  static constexpr int a = 10;
};
```

An `inline` variable is not restricted to only constant expressions, as seen in the following example where the `inline` variable is initialized to a random value between 1 and 6. This value is guaranteed to be the same for all compilation units using this header, even though the value is not set until runtime.

```cpp
#include <cstdlib> // rand, srand
#include <ctime> // time
struct MyStruct {
  static const int die;
};
inline const int MyStruct::die =
  (srand((unsigned)time(0)), rand() % 6 + 1); // 1-6
```

Note the use of the comma operator here, which evaluates the left expression first and then evaluates and returns the right expression. The left expression uses the current time to seed the random number generator with the `srand` function. The right expression retrieves a random integer with the `rand` function and formats the integer into the 1–6 range.

## Include Guards

An important point to bear in mind when using header files is that a shared code entity may only be defined once. Consequently, including the same header file more than once will likely result in compilation errors. A common way to prevent this is to use a so-called include guard. An include guard is created by enclosing the whole header in an `#ifndef` section that checks for a macro specific to that header file. Only when the macro is not defined is the file included. The macro is then defined, which effectively prevents the file from being included again.

```cpp
// MyApp.h
#ifndef MYAPP_H
#define MYAPP_H
// ...
#endif // MYAPP_H
```

Most compilers also support the nonstandard `#pragma once` directive, which serves the same purpose as include guards but with less code. Place the directive in the header file to make sure it is included only once.

```cpp
#pragma once
```

Before including a header file, it may also be a good idea to check if it exists. For this purpose, C++17 added the `__has_include` preprocessor expression, which evaluates to true if the header file is found.

```cpp
#if __has_include("myapp.h")
#include "myapp.h"
#endif
```

## Modules

A [module](glossary.md#module) is a set of one or more source files that are compiled independently and then imported into another translation unit. Modules were standardized in C++20 to address common header problems such as include-order dependencies, macro leakage, naming collisions, and repeated parsing of the same headers. In large projects, modules can also improve build times because a module interface is compiled once and reused.

A module interface declares the module name with `export module`. Only entities explicitly marked with `export` are visible to importers; other declarations remain internal to the module.

```cpp
// mymodule.ixx / mymodule.cppm (file extension depends on the toolchain)
export module mymodule; // declare module name

#define VALUE 5
int hidden() { return VALUE; }
export int getValue() { return hidden(); }
```

An implementation can be split into separate module units. An implementation unit uses `module mymodule;` (without `export`) and can define the module's exported declarations.

```cpp
// mymodule.ixx / mymodule.cppm
export module mymodule;
export int getValue();

// mymodule_impl.cpp
module mymodule; // implementation unit belongs to mymodule
#define VALUE 5
int hidden() { return VALUE; }
int getValue() { return hidden(); }
```

A source file imports a module with `import`. Import declarations appear at global scope and end with a semicolon.

<!-- check: skip: C++20 modules need compiler-specific setup (see note below) -->
```cpp
// MyApp.cpp
import mymodule; // import module
#include <iostream>

int main()
{
  std::cout << getValue(); // "5"
}
```

Some standard library headers may also be importable as header units (for example, `import <iostream>;`), but support depends on the compiler, standard library, and build system. Module file extensions and build steps are also toolchain-specific (`.ixx` is common in MSVC projects, while Clang/GCC projects often use `.cppm` or configure module files explicitly). For current, compiler-specific setup, use your compiler/build-system documentation (for example CMake's C++ modules support, MSVC `/std:c++20` module builds, Clang `-std=c++20` modules, or GCC `-fmodules-ts`/current module flags as documented by your toolchain).
## What You Learned

- Templates let you write generic functions/classes for many types.
- Headers declare interfaces; source files define implementations.
- C++20 concepts constrain template parameters for clearer errors.

## Exercises

1. Write a template function `maxValue(T a, T b)`. *(Expected: works for int and double.)*
2. Create a small header/source pair for a function like `add(int,int)`. *(Hint: declaration in .h, definition in .cpp.)*
3. Add a simple concept or `requires` constraint to a template. *(Hint: `std::integral`.)*
4. Write a class template `Box<T>` that stores one value and returns it. *(Hint: `template<typename T> class Box`.)*
5. Build a `Stack<T>` class template backed by `std::vector<T>` with `push()` and `top()`. *(Expected: works for both `int` and `string`.)*
