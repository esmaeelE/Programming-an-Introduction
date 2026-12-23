# Functions

![Functions banner showing inputs flowing into a function and producing a return value](images/banner-04.svg)

*A function packages logic behind a name: it receives parameters, does work, and can return a result.*

This chapter explains how to package reusable logic into functions.

Functions are reusable blocks of code that run only when you call them.

![Diagram showing main calling a function with arguments and receiving a return value](images/fig-function-call.svg)

*When a function is called, execution jumps to the function, runs its code, then returns to the caller.*

## Defining Functions

A function can be created by typing `void` followed by the function’s name, a set of parentheses, and a code block. The `void` keyword means that the function will not return a value. A common naming convention for functions is to name them in the same way as variables—a descriptive name with each word initially capitalized, except for the first one.

```cpp
#include <iostream>
using namespace std;

void myFunction()
{
  cout << "Hello World";
}
```

## Calling Functions

The function above prints a text message when it is called. To invoke it from `main`, write the function's name followed by a set of parentheses.

```cpp
int main()
{
  myFunction(); // "Hello World"
}
```

**How this runs:**
1. Program starts in `main()`.
2. `main()` calls `myFunction()`.
3. Control moves into `myFunction()`, prints `Hello World`.
4. When `myFunction()` finishes, control returns to `main()`.

![Diagram of the call stack with main on top and the called function below](images/fig-call-stack.svg)

*Each call pushes a new frame; returning pops it off.*

## Function Parameters

The parentheses that follow the function name are used to pass arguments to the function. To do this, you must first add the corresponding parameters to the function declaration in the form of a comma-separated list.

```cpp
void myFunction(string a, string b)
{
  cout << a << " " << b;
}
```

A function can be defined to take any number of parameters, and those parameters can have any data types. Make sure the function is called with the same types and number of arguments.

```cpp
myFunction("Hello", "World"); // "Hello World"
```

To be precise, parameters appear in function definitions, while arguments appear in function calls. In practice, the two terms are sometimes used interchangeably.

### Example: Function with Parameters

```cpp
#include <iostream>
using namespace std;

void greet(string name, int age)
{
  cout << "Name: " << name << "\n";
  cout << "Age: " << age << "\n";
}

int main()
{
  greet("Amina", 20);
  greet("Omar", 21);
}
```

**Explanation:**
- `name` and `age` are parameters (placeholders in the function [definition](glossary.md#definition)).
- `"Amina"` and `20` are arguments (actual values passed in the call).
- The same function is reused for different students by changing the arguments.

## Default Parameter Values

Parameters can be given default values by assigning them in the parameter list.

```cpp
void myFunction(string a, string b = "Earth")
{
  cout << a << " " << b;
}
```

Then, if that argument is unspecified when the function is called, the default value will be used instead. For this to work, it is important that the parameters with default values are to the right of those without default values.

```cpp
myFunction("Hello"); // "Hello Earth"
```

## Function Overloading

A function in C++ can be defined multiple times with different parameters. This is a powerful feature called function overloading, and it allows a single function name to handle a variety of argument types without the programmer having to create separate functions for each.

```cpp
void myFunction(string a, string b) { cout << a << " " << b; }
void myFunction(string a) { cout << a; }
void myFunction(int a) { cout << a; }
```

## Return Statement

A function can return a value. The `void` keyword is then replaced with the data type the function will return, and the `return` keyword must be added to the function’s body followed by an argument of the specified return type. Remember that all branches in the function must return a value.

```cpp
int getSum(int a, int b)
{
  return a + b;
}
```

The `return` statement is a jump statement that causes the function to exit and return the specified value to the place where the function was called. For example, the previously defined function can be used with the output stream since it evaluates to an integer.

```cpp
cout << getSum(5, 10); // "15"
```

You can also store the returned value in a variable:

```cpp
int result = getSum(5, 10);
cout << result; // "15"
```

**Explanation:** `getSum(5, 10)` calculates `5 + 10`, returns `15`, and that value replaces the function call in the expression.

The `return` statement can also be used in `void` functions to exit before the end of the function block is reached.

```cpp
void dummy() { return; }
```

Although the `main` function is set to return an integer type, it does not have to explicitly return a value. This is because the compiler will automatically add a `return 0` statement to the end of the `main` function.

```cpp
int main() { return 0; }
```

## Forward Declaration

In C++, a function must be declared before it can be called. This does not mean the function has to be defined before it is called—only that its declaration must be visible so the compiler knows it exists. Such a forward declaration is called a prototype.

```cpp
void myFunction(int a); // prototype
int main()
{
  myFunction(0);
}
void myFunction(int a) {} // definition
```

Parameter names in a prototype are optional; only the types are required. Including the names is still good practice because they document the function and appear in `IntelliSense`.

```cpp
void myFunction(int);
```

## Pass by Value

In C++, variables of both primitive and object data types are by default passed by value. This means that only a copy of the value or object is passed to the function. Therefore, changing the parameter in any way will not affect the original, and passing a large object will be slow.

```cpp
#include <iostream>
#include <vector>
using namespace std;

void change(int i) { i = 10; }
void change(vector<int> a) { a.at(0) = 5; }

int main()
{
  int x = 0; // value type
  change(x); // copy of x is passed
  cout << x; // "0"

  vector<int> v { 3 }; // reference type
  change(v); // object copy is passed
  cout << v.at(0); // "3"
}
```

**Explanation:** `change` receives copies. The copies are modified, but `x` and `v` in `main()` remain unchanged.

## Pass by Reference

To pass a variable by reference instead, add an ampersand before the parameter's name in the function's definition. When arguments are passed by reference, both primitive and object data types can be changed, and the changes affect the original variable.

```cpp
void change(int& i) { i = 10; }

int main()
{
  int x = 0; // value type
  change(x); // reference is passed
  cout << x; // "10"
}
```

## Pass by Address

As an alternative to passing by reference, arguments may also be passed by address using pointers. This passing technique serves the same purpose as passing by reference, but uses pointer syntax instead.

```cpp
void change(int* i) { *i = 10; }

int main()
{
  int x = 0;  // value type
  change(&x); // address is passed
  cout << x;  // "10"
}
```

One difference is that pointers can be null, whereas references cannot. So if the function should not allow null arguments, it is preferable to use pass by reference.

![Comparison of pass by value, pass by reference, and pass by address](images/fig-pass-by.svg)

*Value copies; reference and address reach the original variable.*

## Return by Value, Reference, or Address

In addition to passing variables by value, reference, or address, a variable may also be returned in one of these ways. Normally, a function returns by value, in which case a copy of the value is returned to the caller.

```cpp
int byVal(int i) { return i + 1; }

int main()
{
  int a = 10;
  cout << byVal(a); // "11"
}
```

To return by reference instead, place an ampersand after the function’s `return` type. The function must then return an object that will still exist after the call (for example, an argument that was passed in by reference). Never return a reference to a local variable, because local storage is released when the function ends.

```cpp
int& byRef(int& i) { return i; }

int main()
{
  int a = 10;
  cout << byRef(a); // "10"
}
```

To return by address, you append the dereference operator (`*`) to the function’s return type. This return technique has the same two restrictions as when returning by reference—the address of a variable must be returned and the returned variable must not be local to the function.

```cpp
int* byAdr(int* i) { return i; }

int main()
{
  int a = 10;
  cout << *byAdr(&a); // "10"
}
```

If a function returns a pointer, it may be unclear whether the function allocated memory dynamically and who is responsible for freeing it. For that reason, prefer returning by reference, or return a smart pointer (covered in a later chapter) when ownership must be transferred.

## Inline Functions

Every function call has a small performance overhead. To reduce it, you can suggest that the compiler `inline` calls to a specific function by using the `inline` modifier. This is best suited to small functions called inside loops. Avoid inlining large functions, because duplicating their code can increase binary size and hurt performance.

```cpp
inline int myInc(int i) { return ++i; }
```

The `inline` keyword is only a recommendation. The compiler may, in its attempts to optimize the code, choose to ignore this recommendation, and it may also `inline` functions that do not have the `inline` modifier. Modern compilers are very good at automatically determining which functions to `inline`.

## Auto and Decltype

Two keywords were introduced in C++11: `auto` and `decltype`. Both of these keywords are used for type deduction during compilation. The `auto` keyword works as a placeholder for a type and instructs the compiler to automatically deduce the type of the variable based on its initializer.

```cpp
auto i = 5;     // int
auto d = 3.14;  // double
auto b = false; // bool
```

The `auto` keyword resolves to the core type of the initializer, which means that any reference and constant specifiers are dropped.

```cpp
const int& iRef = i;
auto myAuto = iRef; // int
```

Dropped specifiers can be manually reapplied as needed. The ampersand here creates a regular ([lvalue](glossary.md#lvalue)) reference.

```cpp
const auto& myRef = iRef; // const int&
```

Alternatively, two ampersands can be used. This normally designates an [rvalue reference](glossary.md#rvalue-reference), but in the case of `auto`, it makes the compiler automatically deduce either an rvalue or an lvalue reference, based on the given initializer.

```cpp
int i = 1;
auto&& a = i; // int& (lvalue reference)
auto&& b = 2; // int&& (rvalue reference)
```

The `auto` specifier may be used anywhere a variable is declared and initialized. For instance, the type of the following `for` loop [iterator](glossary.md#iterator) is set to `auto`, since the compiler can easily deduce the type. The iterator is specified as a reference. This gives better performance as it prevents copies from being made when looping over elements of a potentially large object.

```cpp
#include <iostream>
#include <vector>
using namespace std;
// ...
vector<int> myVector { 1, 2, 3 };
for (auto& x : myVector) { cout << x; } // "123"
```

Prior to C++11, there was no range-based `for` loop or `auto` specifier. Iterating over a `vector` then required a more verbose syntax, such as the one shown here.

```cpp
for (vector<int>::size_type i = 0; i != myVector.size(); i++) {
  cout << myVector[i]; // "123"
}
```

The `decltype` specifier works similarly to `auto`, except that it deduces the exact declared type of a given expression, including references. This expression is specified in parentheses.

```cpp
int i = 1;
int& myRef = i;
auto a = myRef; // int
decltype(myRef) b = myRef; // int&
```

In C++14, `auto` may be used as the expression for `decltype`. The keyword `auto` is then replaced with the initializing expression, allowing the exact type of the initializer to be deduced.

```cpp
decltype(auto) c = myRef; // int&
```

Using `auto` is often the simpler choice when an initializer is available. `decltype` is mainly used to forward function return types, without having to consider whether it is a reference or value type.

```cpp
decltype(5) getFive() { return 5; } // int
```

C++11 added a trailing return type syntax, which allows a function’s `return` value to be specified after the parameter list, following an arrow (`->`). This enables the parameters to be used when deducing the return type with `decltype`. Here, `auto` simply indicates that the trailing return type syntax is being used.

```cpp
auto getValue(int x) -> decltype(x) { return x; } // int
```

The ability to use `auto` for return type deduction was added in C++14. This enabled the return type to be deduced directly from the `return` statement.

```cpp
auto getValue(int x) { return x; } // int
```

Moreover, `auto` can be used together with `decltype` to deduce the exact type following the rules of `decltype`. This is mainly useful in the context of generic programming with `templates`, when the concrete types are not known until the code is instantiated.

```cpp
decltype(auto) getRef(int& x) { return x; } // int&
```

Type deduction mainly reduces verbosity and improves readability, especially for complicated types that are hard to determine or write. In modern IDEs, you can still hover over a variable to see its deduced type.

## Returning Multiple Values

A convenient way to return multiple values from a function is to use a `tuple`. Tuples are objects that pack elements of different types into a single object.

```cpp
#include <tuple>
#include <iostream>
using namespace std;

tuple<int, double, char> getTuple()
{
  return tuple<int, double, char>(5, 1.2, 'b');
}
```

The function can be simplified using the `auto` keyword and the `std::make_tuple` function. This function automatically deduces the types based on the provided arguments and returns a `tuple`.

```cpp
auto getTuple()
{
  return make_tuple(5, 1.2, 'b');
}
```

Individual `tuple` elements can be extracted with the `std::get` function.

Angle brackets (`<>`) are used to specify the index for the element to be retrieved. Alternatively, the type name can be used to retrieve the element if there is only one element of that type.

```cpp
int main()
{
  auto mytuple = getTuple();
  cout << get<0>(mytuple) // "5"
    << get<char>(mytuple); // "b"
}
```

Another way to unpack a `tuple` is with the `std::tie` function, which will bind one or more `tuple` elements to the provided arguments. The `std::ignore` placeholder can be used to skip certain elements of the `tuple`.

```cpp
int main()
{
  int i;
  double d;

  // Unpack tuple into variables
  tie(i, d, ignore) = getTuple();
  cout << i << " " << d; // "5 1.2"
}
```

A feature called structured bindings was added in C++17, providing special language support for packing and unpacking `tuple`-like objects. With this feature, the `std::make_tuple` function can be replaced with the following more concise code.

```cpp
auto getTuple()
{
  return tuple(5, 1.2, 'b');
}
```

Unpacking the elements is likewise simplified and no longer requires the `std::tie` function. The variables are declared automatically.

```cpp
int main()
{
  auto [i, d, c] = getTuple();
  cout << i; // "5"
}
```

## Lambda Functions

C++11 added the ability to create lambda functions, which are unnamed function objects. This provides a compact way to define functions at their point of use, without having to create a named function or function object somewhere else. The following example creates a lambda that accepts two `int` arguments and returns their sum.

```cpp
auto sum = [](int x, int y) -> int
{
  return x + y;
};

cout << sum(2, 3); // "5"
```

Including the return type is optional if the compiler can deduce the `return` value from the lambda. In C++11, this required the lambda to contain only a single `return` statement, whereas C++14 extended return type deduction to any lambda function. The arrow (`->`) is also omitted when you leave out the return type.

```cpp
auto sum = [](int x, int y) { return x + y; };
```

C++11 requires lambda parameters to be declared with concrete types. This requirement was relaxed in C++14, allowing lambdas to use `auto` type deduction. These are called generic lambda expressions.

```cpp
auto sum = [](auto x, auto y) { return x + y; };
```

Lambdas are typically used for specifying simple functions that are only used once, often by passing the function object as an argument to another function. This can be done using a function wrapper with a matching parameter list and return type, as in the following example.

```cpp
#include <iostream>
#include <functional>
using namespace std;

void call(int arg, function<void(int)> func) {
  func(arg);
}

int main() {
  auto printSquare = [](int x) { cout << x*x; };
  call(2, printSquare); // "4"
}
```

All lambdas start with a set of square brackets, called the capture clause. This clause specifies variables from the surrounding scope that can be used within the lambda body. This effectively passes additional arguments to the lambda without the need to specify these in the parameter list of the function wrapper. The previous example can therefore be rewritten in the following way.

```cpp
void call(function<void()> func) { func(); }

int main() {
  int i = 2;
  auto printSquare = [i]() { cout << i*i; };
  call(printSquare); // "4"
}
```

The variable here is captured by value, and so a copy is used within the lambda. Variables can also be captured by reference using the familiar ampersand prefix. The lambda here is defined and called in the same statement.

```cpp
int a = 1;
[&a](int x) { a += x; }(2);
cout << a; // "3"
```

A default capture mode at the start of the capture clause indicates how any unspecified variable used inside the lambda is to be captured. `[=]` means that such variables are captured by value, and `[&]` captures them by reference. Variables captured by value are normally constant, but the `mutable` specifier can be used to allow such variables to be modified.

```cpp
int a = 1, b = 1;
[&, b]() mutable { b++; a += b; }();
cout << a << b; // "31"
```

As of C++14, variables may also be initialized inside the lambda capture clause. Such variables will be type-deduced as if they were declared with `auto`. The parameter list following the capture clause may be omitted, as done here, provided that it is empty and the `mutable` specifier is not used.

```cpp
int a = 1;
[&, b = 2] { a += b; }();
cout << a; // "3"
```

A lambda that does not capture any variables is called stateless. C++20 added the ability to make stateless lambdas default-constructible and assignable, making the following example valid.

```cpp
auto x = [] { return 3; };

// Default construct new lambda of same type
decltype(x) y;  // valid in C++20
// Make copy of lambda
auto copy = x;

// Assign copy to x since they have same type
x = copy; // valid in C++20
```

Another feature introduced in C++20 was the ability to use lambdas in unevaluated contexts, most notably as the expression for a `decltype` specifier.

```cpp
// Default construct inlined lambda
decltype([]{ return 3; }) a; // valid in C++20
```

## Example: Small Calculator Functions

This example shows how functions make code reusable:

```cpp
#include <iostream>
using namespace std;

int add(int a, int b) { return a + b; }
int multiply(int a, int b) { return a * b; }

int main() {
  cout << "3 + 4 = " << add(3, 4) << "\n";
  cout << "3 * 4 = " << multiply(3, 4) << "\n";
}
```
## What You Learned

- Functions group reusable code under a name.
- Parameters receive input; `return` sends output back.
- Functions can be overloaded, use default values, and pass arguments by value/reference.

## Exercises

1. Write a function `square(int x)` that returns `x * x`. *(Expected: `square(5)` returns `25`.)*
2. Write a function that takes two numbers and returns the larger one. *(Hint: use `if` or `?:`.)*
3. Write a `void` function that prints a greeting for a given name. *(Example: `greet("Amina")` prints `Hello, Amina`.)*
4. Write two overloads of `add`: one for two `int`s and one for two `double`s. *(Hint: same name, different parameter types.)*
5. Write a recursive function `factorial(int n)`. *(Expected: `factorial(5)` returns `120`.)*
