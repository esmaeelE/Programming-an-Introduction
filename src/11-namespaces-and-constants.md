# Namespaces and Constants

![Namespaces and Constants banner showing nested namespaces and constant values](images/banner-11.svg)

*Namespaces prevent name collisions; constants express values that must not change.*

This chapter shows how to organize names and protect values from unintended changes.

Namespaces are used to avoid naming conflicts by allowing entities, such as `classes` and functions, to be grouped under a separate scope. In the following code, there are two `classes` that belong to the global scope. Since both `classes` share the same name and scope, the code will not compile.

![Diagram showing two namespaces containing the same function name](images/fig-namespace.svg)

*Namespaces let you reuse names safely by placing them in different scopes.*

```cpp
class Table {};
class Table {}; // error: class type redefinition
```

One way to solve this problem is to rename one of the conflicting `classes`. Another solution is to group one or both of them under a different `namespace` by enclosing each in a `namespace` block. The `classes` then belong to different scopes and so will no longer cause a naming conflict.

```cpp
namespace furniture
{
  class Table {};
}
namespace html
{
  class Table {};
}
```

## Accessing Namespace Members

To access a member of a `namespace` from outside that `namespace`, you must specify the member’s fully qualified name. This means that the member name has to be prefixed with the `namespace` it belongs to, followed by the scope resolution operator.

```cpp
int main()
{
  furniture::Table fTable;
  html::Table hTable;
}
```

## Nesting Namespaces

`Namespaces` can be nested any number of levels deep to structure code further.

```cpp
namespace furniture
{
  namespace wood { class Table {}; }
}
```

As of C++17, the nesting of `namespaces` can be shortened in the following manner.

```cpp
namespace furniture::wood { class Table {}; }
```

Ensure that the nested `namespace` members are qualified with the full `namespace` hierarchy when using them from another `namespace`.

```cpp
furniture::wood::Table fTable;
```

![Nested boxes showing global, namespace, function, and block scope](images/fig-scope-nesting.svg)

*Inner scopes can see outer names, but not the other way around.*

## Importing Namespaces

To avoid having to specify the `namespace` every time one of its members is used, the `namespace` can be imported into the global or local scope with the help of a `using` directive. This directive consists of the `using` `namespace` keywords followed by the `namespace` to be imported. It can be placed either locally or globally. Locally, the directive will only be in scope until the end of the code block, while at the global scope, it will apply to the whole source file following its declaration.

```cpp
using namespace html; // global namespace import

int main()
{
  using namespace html; // local namespace import
}
```

Remember that importing a `namespace` into the global scope defeats the main purpose of `namespaces`, which is to avoid naming conflicts. Such conflicts, however, are mainly an issue in projects that use several independently developed code libraries.

## Namespace Member Import

If you want to avoid both typing the fully qualified name and importing the whole `namespace`, there is a third alternative available. That is to only import the specific members that are needed from the `namespace`. This is done by declaring one member at a time in a `using` declaration, which consists of the `using` keyword followed by the fully qualified `namespace` member to be imported.

```cpp
using html::Table; // import a single namespace member
```

## Namespace Alias

Another way to shorten a fully qualified name is a `namespace` alias: the `namespace` keyword followed by an alias name, assigned to the full `namespace`.

```cpp
namespace myAlias = furniture::wood; // namespace alias
```

This alias can then be used instead of the `namespace` qualifier that it represents.

```cpp
myAlias::Table fTable;
```

`Namespace` aliases, `using` directives, and `using` declarations may all be declared either globally or locally.

## Type Alias

Aliases can also be created for types. A type alias is defined with a `using` statement. With this syntax, the keyword `using` is followed by the alias name and then assigned the type.

```cpp
using MyType = furniture::wood::Table;
```

The alias can then be used as a synonym for the specified type.

```cpp
MyType t;
```

Before `using` statements were introduced in C++11, type aliases were defined with `typedef`. In such a statement, the `typedef` keyword is followed by the type name and then the alias name. Both methods for declaring aliases are equivalent, but the `using` statement is preferred as it is considered easier to read than the `typedef` statement.

```cpp
typedef furniture::wood::Table MyType;
```

Use aliases with care, because they can hide what a type really is. Used well, a type alias can simplify a long or confusing name and let you change the underlying type in one place.

## Including Namespace Members

Remember that importing a `namespace` in C++ does not make its declarations available by itself. To access the members, the prototypes also have to be visible — for example, by including the appropriate header.

```cpp
// Include input/output prototypes
#include <iostream>

// Import standard library namespace to global scope
using namespace std;
```

## Constants

![Figure comparing const (read-only) with constexpr (compile-time evaluated)](images/fig-constants.svg)

*`const` makes a value read-only; `constexpr` goes further by making it available at compile time.*

A constant is a variable whose value cannot be changed after it is assigned. This lets the compiler prevent accidental modification anywhere in the code.

## Constant Variables

A variable can be made into a constant by adding the `const` keyword either before or after the data type. This modifier means that the variable becomes read-only, and it must therefore be assigned a value at the same time as it is declared. Attempting to change the value anywhere else results in a compile-time error.

```cpp
const int var = 5;
int const var2 = 10; // alternative order
```

## Constant Pointers

When it comes to pointers, `const` can be used in two ways. First, the pointer can be made constant, which means that it cannot be changed to point to another location.

```cpp
int myPointee;
int* const p = &myPointee; // pointer constant
```

Second, the pointee can be declared constant. This means that the variable pointed to cannot be modified through this pointer.

```cpp
const int* q = &myPointee; // pointee constant
```

Both the pointer and the pointee can be declared constant to make them read-only. Reading the type from right to left makes it easier to understand: `r` is a `const` pointer to a `const` `int`.

```cpp
const int* const r = &myPointee; // pointer & pointee constant
```

Constant variables may not be pointed to by a non-constant pointer. This prevents programmers from accidentally rewriting a constant variable using a pointer.

```cpp
const int myConst = 3;
int* s = &myConst; // error: const to non-const assignment
```

## Constant References

References can be declared constant in the same way as pointers. However, since reseating a reference is never allowed, declaring the reference as `const` would be redundant. It only makes sense to protect the referent from changing.

```cpp
const int& y = myPointee; // referent constant
```

## Constant Objects

As with variables, pointers, and references, objects can also be declared constant. Take the following `class` as an example.

```cpp
class MyClass
{
public:
  int x;
  void setX(int a) { x = a; }
};
```

A constant object of this `class` cannot be reassigned to another instance. The `const`-ness of an object also affects its fields and prevents them from being changed.

```cpp
const MyClass a, b;
a = b;    // error: object is const
a.x = 10; // error: object field is const
```

## Constant Methods

Because of this last restriction, a non-constant method cannot be called on a constant object since such methods are allowed to change the object’s fields.

```cpp
a.setX(2); // error: cannot call non-const method
```

They may only call constant methods, which are methods that are marked with the `const` modifier before the method body.

```cpp
int getX() const { return x; } // constant method
```

This `const` modifier means that the method is not allowed to modify the state of the object and can therefore safely be called from a constant object of the `class`. More specifically, the `const` modifier applies to the `this` pointer that is implicitly passed to the method. This effectively restricts the method from modifying the object’s fields or calling any non-constant methods in the `class`.

## Constant Return Type and Parameters

In addition to making a method constant, you can make the return type and method parameters read-only. For example, if a constant method returns a field by reference instead of by value, that reference must also be `const` to preserve the object's `const`-ness. Not every compiler catches this subtle mistake.

This habit of marking everything that must not change as `const` is called [const-correctness](glossary.md#const-correctness): it lets the compiler enforce your intent, and it makes the design of a class readable straight from its declarations.

```cpp
const int& getX() const { return x; }
```

As a general rule, pass and return non-primitive objects by `const` reference when mutation is not needed. This avoids unnecessary copies and documents that the object will not be modified.

## Constant Fields

Both `static` and instance fields in a `class` can be declared constant. A constant instance field must be assigned its value using either in-`class` initializers or the constructor initialization list.

```cpp
class MyClass
{
public:
  int a;
  const int b;
  const int c = 3;
  MyClass() : a(1), b(2) {}
};
```

A constant `static` field has to be defined outside of the `class` declaration, in the same way as non-constant `static` fields. The exception to this is when the constant `static` field is either `inline` or of an integer data type. Such a field may also be initialized within the `class` at the same time as the field is declared.

```cpp
class MyClass
{
public:
  const static double c1;
  const inline static double c2 = 1.23;
  const static int c3 = 5;
};
const double MyClass::c1 = 1.23;
```

## Constant Expressions

The keyword `constexpr` was introduced in C++11 to indicate a constant expression. Like `const`, it can be applied to variables to make them constant, causing a [compilation error](glossary.md#compile-error) if any code attempts to modify the value.

```cpp
constexpr int myConst = 5;
myConst = 3; // error: variable is const
```

Unlike `const` variables, which may be assigned at runtime, a constant expression variable will always be computed at compile time. Such a variable can therefore be used whenever a compile-time constant is needed, such as in array or `enum` declarations. Prior to C++11, this was only allowed for constant integer and enumeration types.

```cpp
int myArray[myConst + 1]; // allowed
```

Functions and `class` constructors may also be defined as constant expressions, which is not allowed with `const`. Using `constexpr` on a function limits what the function is allowed to do. In short, the function can only reference other `constexpr` functions and global `constexpr` variables.

```cpp
constexpr int getDefaultSize(int multiplier)
{
  return 3 * multiplier;
}
```

The `return` value for a `constexpr` function is guaranteed to be evaluated at compile time only when its arguments are constant expressions, and the `return` value is used where a compile-time constant is necessary.

```cpp
// Compile-time evaluation
int myArray[getDefaultSize(10)];
```

If the function is called without constant arguments, it returns a value at runtime like a regular function.

```cpp
// Runtime evaluation
int mul = 10;
int size = getDefaultSize(mul);
```

As of C++17, a lambda expression is implicitly `constexpr` if it satisfies the conditions of a `constexpr` function. Such a lambda may therefore also be used in a compile-time context.

```cpp
auto answer = [](int i) { return 10 + i; };
constexpr int reply = answer(32); // "42"
```

Constructors can be declared with `constexpr`, to construct a constant expression object. Such a constructor must be trivial.

```cpp
class Circle
{
public:
  int r;
  constexpr Circle(int x) : r(x) {}
};
```

When called with a constant expression argument, the result will be a compile-time generated object with read-only fields. With any other arguments, it will behave as an ordinary constructor.

```cpp
// Compile-time object
constexpr Circle c1(5);

// Runtime object
int x = 5;
Circle c2(x);
```

One additional use for `constexpr` was added in C++17: the ability to evaluate conditional statements at compile time. This feature allows branches of an `if` statement to be discarded at compile time based on a constant condition, potentially reducing compilation time as well as the size of the compiled file.

```cpp
constexpr int debug = 0;
if constexpr (debug) {
  // Discarded if condition is false
}
```

Before C++20, `virtual` functions could not be defined as `constexpr`. This restriction was lifted in C++20, allowing such `virtual` functions to be called within a constant expression. A `constexpr` `virtual` function can override a non-`constexpr` `virtual` function, as seen in the following example.

```cpp
struct Parent {
  virtual int num() const = 0;
};
struct Child : public Parent {
  constexpr virtual int num() const { return 3; }
};
constexpr Child c;
static_assert( c.num() == 3, "num is not 3" );
```

The `static_assert` declaration seen here is used to make an assertion at compile time. If the assertion fails, which occurs when the condition evaluates to false, the compiler halts compilation and displays the error message.

## Immediate Functions

As mentioned previously, the `return` value of a `constexpr` function is not always required to be evaluated at compile time. For such a purpose, C++20 introduced immediate functions. An immediate function is defined using the `consteval` keyword, which designates that the function must always return a compile-time constant. Such a function can be used in a context requiring a constant expression, as seen in the following example.

```cpp
consteval int doubleIt(int i) {
  return 2 * i;
}
constexpr int a = doubleIt(10); // ok
int x = 10;
int b = doubleIt(x); // error: call does not produce a constant
```

## Constinit

C++20 also introduced `constinit` for variables with static or thread storage duration. It requires the variable to be initialized at compile time, which helps avoid the static initialization order fiasco. Unlike `constexpr`, `constinit` does not make the variable constant.

```cpp
constinit int counter = 0; // compile-time initialization
counter = 1;               // ok: variable is mutable
```

## Constant Guideline

In general, it is a good idea to always declare variables as constants if they do not need to be modified. This ensures that the variables are not changed anywhere in the program by mistake, which in turn will help prevent bugs. There is also a performance gain by giving the compiler the opportunity to hard-code constant expressions into the compiled program. This allows the expression to be evaluated only once—during compilation—rather than every time the program runs.
## What You Learned

- Namespaces organize code and prevent name conflicts.
- `const` protects values from modification.
- `constexpr`/`consteval` support compile-time evaluation.

## Exercises

1. Create two namespaces with a function named `greet()` and call both. *(Hint: `A::greet(); B::greet();`)*
2. Declare a `const double pi = 3.14159;` and use it in a calculation. *(Example: area of circle.)*
3. Write a small `constexpr` function that returns the square of a number. *(Expected: `square(4)` is `16`.)*
4. Two namespaces both define `greet()`. Use `using namespace` for both and explain the resulting conflict. *(Hint: the compiler cannot pick one.)*
5. Declare a `constexpr` array size and create an array of that size. *(Hint: `constexpr int N = 5; int a[N];`.)*
