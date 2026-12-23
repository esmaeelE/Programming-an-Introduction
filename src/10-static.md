# Static

![Static banner showing multiple calls sharing one static variable](images/banner-10.svg)

*A `static` member or local has one shared lifetime/state instead of one per object or call.*

This chapter covers `static` members and variables that belong to a `class` or translation unit rather than a single object.

The `static` keyword is used to create `class` members that exist in only one copy, which belongs to the `class` itself. These members are shared among all instances of the `class`. This is different from instance (non-`static`) members, which are created as new copies for each new object.

## Static Fields

A `static` field (`class` field) is initialized outside of the `class` declaration. This initialization will take place only once, and the `static` field will then remain initialized throughout the life of the application.

![Diagram showing several objects sharing one static field](images/fig-static-shared.svg)

*All objects of the class share the same static field.*

```cpp
class MyCircle
{
public:
  double r; // instance field (one per object)
  static double pi; // static field (only one copy)
};

double MyCircle::pi = 3.14159;
```

To access a `static` member from outside the `class`, use the class name followed by the scope resolution operator and the member name. That means you do not need to create an instance of the class to reach a `static` member.

```cpp
int main()
{
  double p = MyCircle::pi;
}
```

There are two exceptions to the rule that all `static` fields must be initialized outside of the `class`. The first exception is if the `static` field is of an integral or `enum` type and it is declared as a constant, using the `const` modifier. The second exception is if the field uses the `inline` modifier, a feature introduced in C++17.

```cpp
class MyClass
{
  static inline double myDouble = 1.23;
  static const int myInt = 1;
};
```

## Static Methods

In addition to fields, methods can also be declared as `static`, in which case they can also be called without having to create an instance of the `class`. However, because a `static` method is not part of any instance, it cannot use instance members as it does not have an implicit `this` pointer. Methods should therefore only be declared `static` if they provide functionality that is independent of any instance variables. Instance methods, in contrast to `static` methods, can use both `static` and instance members.

```cpp
class MyCircle
{
public:
  double r;
  static inline double pi = 3.14159;
  double getArea() { return pi * r * r; }
  static double newArea(double a) { return pi * a * a; }
};

int main()
{
  double a = MyCircle::newArea(1);
}
```

## Static Local Variables

Local variables inside a function can be declared as `static` to make the function remember the variable for the lifetime of the application. A `static` local variable is only initialized once, the first time execution reaches the declaration; every subsequent pass skips the initialization.

```cpp
void myFunc()
{
  static int count = 0; // holds # of calls to function
  count++;
}
```

![Timeline comparing a normal local variable with a static local across three calls](images/fig-static-lifetime.svg)

*Only the `static` variable keeps its value between calls.*

## Static Global Variables

One last place where the `static` keyword can be applied is to global variables and free functions. This gives them internal [linkage](glossary.md#linkage), meaning they are visible only within the current source file and can help avoid naming conflicts.

```cpp
// Only visible within this source file
static int myGlobal;
static void helper() {}
```

This use of `static` is still valid, but for C++ code the preferred way to limit entities to a single source file is to place them in an unnamed `namespace`.

```cpp
namespace
{
  // Only visible within this source file
  int myGlobal;
}
```

## Static vs Global Variables

A `static` global variable and an ordinary global variable both live for the whole
program, but they differ in **linkage** — whether other source files can see them.

![Two panels showing a global variable reachable from two files and a static variable reachable from one](images/fig-static-global.svg)

*`static` gives internal linkage: the name stops at the end of its file.*

```cpp
int shared = 0;        // external linkage: other .cpp files can use it
static int hidden = 0; // internal linkage: only this .cpp file can use it
```

The difference matters once a program has more than one source file:

| | Global variable | `static` global variable | `static` class member |
|---|---|---|---|
| Visible in | every file that declares it | only its own file | wherever the class is known |
| Linkage | external | internal | external (accessed as `C::m`) |
| Name-clash risk | high | none | none (encapsulated) |
| Lifetime | whole program | whole program | whole program |
| Reached by | plain name | plain name | `ClassName::name` |

Class members are usually the better choice: they keep the shared value inside the
type it belongs to instead of floating in the global namespace.

## Static Members in Multiple Files

A `static` data member must be **defined exactly once** in the whole program. This
is the One Definition Rule (ODR), and it is the most common source of linker errors
for beginners.

The traditional approach is to declare the member inside the class and define it in
exactly one `.cpp` file:

```cpp
// MyCircle.h
class MyCircle
{
public:
  static double pi;      // declaration only
};

// MyCircle.cpp   (included from one file only)
double MyCircle::pi = 3.14159;
```

Since C++17 the `inline` keyword lets you declare and define the member in one
place, which is safe to put in a header that many files include:

```cpp
// MyCircle.h
class MyCircle
{
public:
  static inline double pi = 3.14159;   // single definition, header-safe
};
```

If you forget `inline` and put `double MyCircle::pi = 3.14159;` directly in the
header, every file that includes it gets its own copy and the linker reports
`multiple definition of 'MyCircle::pi'`.

## Singleton Pattern

A classic use of `static` is the **singleton** — a class that allows exactly one
object for the whole program. It combines a `static` method (to reach the object)
with a `static` local (to create it once):

```cpp
#include <iostream>
#include <string>
using namespace std;

class Logger
{
  Logger() {}                                 // private: no one can create it
  Logger(const Logger&) = delete;             // no copying
  Logger& operator=(const Logger&) = delete;  // no assignment

public:
  static Logger& instance()
  {
    static Logger log;     // created on the first call, destroyed at exit
    return log;
  }

  void write(const string& msg) { cout << msg << "\n"; }
};

int main()
{
  Logger::instance().write("program started");
  Logger::instance().write("still one Logger");
}
```

Because the constructor is `private`, the only way in is `Logger::instance()`, and
the `static` local inside it guarantees a single object. Use this pattern sparingly
— a global object that is easier to test is often the better choice.

## Example: Counting Objects

A static field is useful when all objects need to share one value:

```cpp
#include <iostream>
using namespace std;

class Counter {
public:
  static inline int total = 0;
  Counter() { total++; }
};

int main() {
  Counter a;
  Counter b;
  cout << Counter::total; // "2"
}
```

## When to Use `static`

| Reach for `static` when… | Avoid `static` when… |
|---|---|
| Every object must share one value (counters, constants, configuration) | The value belongs to one particular object |
| A function needs no instance state, so it can run without an object | The function reads or changes instance fields |
| A value must survive between calls (cached result, running total) | You need a fresh value on every call |
| A helper should stay private to one source file | Other files need to use it |
| Exactly one instance should exist (see the singleton) | You need several independent instances |

**Rule of thumb:** `static` state is shared state, and shared state is hard to
reason about. Start by passing data as parameters and returning results; introduce
`static` only when something genuinely has one copy for the whole program.

## What You Learned

- `static` members belong to the class, not to any one object.
- A `static` field has exactly one copy, shared by every instance.
- Static methods can be called without creating an object, and have no `this`.
- `static inline` (C++17) lets a static field be defined right in the header.
- Static local variables keep their value between function calls, and are initialized only once.
- A `static` global has internal linkage: it is visible only inside its own source file.
- Static members must be defined exactly once — the One Definition Rule.
- The singleton pattern uses a private constructor plus a `static` method and a `static` local.
- `static` is shared state: prefer parameters until something truly needs one copy.

## Exercises

1. Create a class with a static counter that tracks how many objects were created. *(Expected: 3 objects => counter 3.)*
2. Write a function with a static local variable and call it 3 times. *(Hint: value persists between calls.)*
3. Explain the difference between a normal field and a static field. *(Hint: per-object vs shared.)*
4. Add a `static` method that returns how many objects exist so far. *(Hint: `static int count();`.)*
5. Put a static local in two different functions and show that each function has its own copy. *(Expected: one function's counter does not affect the other.)*
