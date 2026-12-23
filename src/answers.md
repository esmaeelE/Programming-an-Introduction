# Answers to Exercises

*Work through an exercise first, then compare with the solution here. There is usually more than one correct way to solve each one.*

## Chapter 1: Getting Started

**1.** Your name and three things you like.

```cpp
#include <iostream>
using namespace std;

int main()
{
  cout << "Amina\n";
  cout << "I like C++\n";
  cout << "I like Linux\n";
  cout << "I like chess\n";
}
```

**Output:**
```text
Amina
I like C++
I like Linux
I like chess
```

**2.** A rectangle of asterisks — three rows of five.

```cpp
#include <iostream>
using namespace std;

int main()
{
  cout << "*****\n";
  cout << "*****\n";
  cout << "*****\n";
}
```

**Output:**
```text
*****
*****
*****
```

**3.** *(This one is an experiment rather than a program.)* Delete the `;` from a `cout` line and you get this:

```cpp
#include <iostream>
using namespace std;

int main()
{
  cout << "hello"   // error: the ';' is missing here
  cout << "world\n";
}
```

`g++` then reports:

```text
main.cpp: In function 'int main()':
main.cpp:6:18: error: expected ';' before 'cout'
    6 |   cout << "hello"
      |                  ^
      |                  ;
```

Put the `;` back and it compiles again. Notice that the message points at line 7, not line 6 — the compiler only discovers the problem when it reaches the next token. That is why error messages are often reported on the line *after* the actual mistake.

**4.** Read an age and print it ten years later.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int age;
  cin >> age;
  cout << age + 10 << "\n";
}
```

**Input:**
```text
20
```

**Output:**
```text
30
```

**5.** The program from the exercise, with the values it prints.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int a = 5;
  int b = 7;
  cout << a + b << "\n"; // 12
  cout << a * b << "\n"; // 35
  cout << a << b << "\n";   // 57
}
```

**Output:**
```text
12
35
57
```

`a << b` does not multiply anything: `<<` is the stream insertion operator, so it prints `5` and then `7` with no separator — giving `57`.

## Chapter 2: Variables and Operators

**1.** Sum, difference, and product of two integers.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int a = 10, b = 4;
  cout << "sum: " << a + b << "\n";        // 14
  cout << "difference: " << a - b << "\n"; // 6
  cout << "product: " << a * b << "\n";    // 40
}
```

**Output:**
```text
sum: 14
difference: 6
product: 40
```

**2.** Check whether a number is greater than 100.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int n = 150;
  if (n > 100)
    cout << n << " is greater than 100";
}
```

**Output:**
```text
150 is greater than 100
```

**3.** `5 + 2 * 3` evaluates to **11**. Multiplication has higher precedence than addition, so `2 * 3` runs first (`6`), then `5 + 6` gives `11`.

```cpp
#include <iostream>
using namespace std;

int main()
{
  cout << 5 + 2 * 3; // 11
}
```

**Output:**
```text
11
```

**4.** One variable of each basic type, printed with a label.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int    n   = 42;
  double pi  = 3.14;
  char   c   = 'A';
  bool   ok  = true;

  cout << "int: " << n << "\n";
  cout << "double: " << pi << "\n";
  cout << "char: " << c << "\n";
  cout << "bool: " << (ok ? "true" : "false") << "\n";
}
```

**Output:**
```text
int: 42
double: 3.14
char: A
bool: true
```

**5.** Swap two integers using a third variable.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int a = 10, b = 20;

  int temp = a; // save a
  a = b;        // a takes b's value
  b = temp;     // b takes a's old value

  cout << "a = " << a << ", b = " << b << "\n"; // a = 20, b = 10
}
```

**Output:**
```text
a = 20, b = 10
```

## Chapter 3: Control Flow

**1.** Positive, negative, or zero.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int n = -5;
  if (n > 0)
    cout << "positive";
  else if (n < 0)
    cout << "negative";
  else
    cout << "zero";
}
```

**Output:**
```text
negative
```

**2.** Print 1 to 10 with a `for` loop.

```cpp
#include <iostream>
using namespace std;

int main()
{
  for (int i = 1; i <= 10; i++)
    cout << i << " ";
}
```

**Output:**
```text
1 2 3 4 5 6 7 8 9 10
```

**3.** Day name with `switch`.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int day = 3;
  switch (day)
  {
    case 1: cout << "Monday";    break;
    case 2: cout << "Tuesday";   break;
    case 3: cout << "Wednesday"; break;
    case 4: cout << "Thursday";  break;
    case 5: cout << "Friday";    break;
    case 6: cout << "Saturday";  break;
    case 7: cout << "Sunday";    break;
    default: cout << "invalid day"; break;
  }
}
```

**Output:**
```text
Wednesday
```

**4.** Even numbers from 1 to 20.

```cpp
#include <iostream>
using namespace std;

int main()
{
  for (int i = 1; i <= 20; i++)
    if (i % 2 == 0)
      cout << i << " "; // 2 4 6 8 10 12 14 16 18 20
}
```

**Output:**
```text
2 4 6 8 10 12 14 16 18 20
```

**5.** Sum of the digits of `1234` is **10**. Repeatedly take the last digit with `% 10`, add it, then drop it with `/ 10`.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int n = 1234, sum = 0;
  while (n > 0)
  {
    sum += n % 10; // add the last digit
    n /= 10;       // remove the last digit
  }
  cout << sum; // 10
}
```

**Output:**
```text
10
```

## Chapter 4: Functions

**1.** A `square` function.

```cpp
#include <iostream>
using namespace std;

int square(int x) { return x * x; }

int main()
{
  cout << square(5) << "\n";
}
```

**Output:**
```text
25
```

**2.** Return the larger of two numbers.

```cpp
#include <iostream>
using namespace std;

int maxOf(int a, int b)
{
  return a > b ? a : b;
}

int main()
{
  cout << maxOf(3, 7) << "\n";
}
```

**Output:**
```text
7
```

**3.** A `void` greeting function.

```cpp
#include <iostream>
#include <string>
using namespace std;

void greet(string name)
{
  cout << "Hello, " << name << "\n";
}

int main()
{
  greet("Amina");
}
```

**Output:**
```text
Hello, Amina
```

**4.** Two overloads of `add`. The compiler picks the version matching the argument types.

```cpp
#include <iostream>
using namespace std;

int    add(int a, int b)       { return a + b; }
double add(double a, double b) { return a + b; }

int main()
{
  cout << add(2, 3) << "\n";
  cout << add(2.5, 3.1) << "\n";
}
```

**Output:**
```text
5
5.6
```

**5.** Recursive factorial.

```cpp
#include <iostream>
using namespace std;

long factorial(int n)
{
  if (n <= 1) return 1;     // base case
  return n * factorial(n - 1);
}

int main()
{
  cout << factorial(5) << "\n";
}
```

**Output:**
```text
120
```

## Chapter 5: Arrays and Strings

**1.** Largest value in an array of 5 integers.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int a[5] = {3, 9, 2, 7, 5};
  int max = a[0];

  for (int i = 1; i < 5; i++)
    if (a[i] > max)
      max = a[i];

  cout << max; // 9
}
```

**Output:**
```text
9
```

**2.** A `vector` of names printed with a range-based `for`.

```cpp
#include <iostream>
#include <vector>
#include <string>
using namespace std;

int main()
{
  vector<string> names = {"Amina", "Omar", "Sara"};
  for (const auto& n : names)
    cout << n << "\n";
}
```

**Output:**
```text
Amina
Omar
Sara
```

**3.** Join first and last name.

```cpp
#include <iostream>
#include <string>
using namespace std;

int main()
{
  string first = "Amina", last = "Ali";
  cout << first + " " + last; // Amina Ali
}
```

**Output:**
```text
Amina Ali
```

**4.** Reverse an array in place by swapping mirror positions.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int a[5] = {1, 2, 3, 4, 5};

  for (int i = 0; i < 5 / 2; i++)
  {
    int t = a[i];
    a[i] = a[4 - i];
    a[4 - i] = t;
  }

  for (int x : a)
    cout << x << " "; // 5 4 3 2 1
}
```

**Output:**
```text
5 4 3 2 1
```

**5.** Count occurrences of a character.

```cpp
#include <iostream>
#include <string>
using namespace std;

int main()
{
  string s = "banana";
  char target = 'a';
  int count = 0;

  for (char c : s)
    if (c == target)
      count++;

  cout << count; // 3
}
```

**Output:**
```text
3
```

## Chapter 6: Pointers and References

**1.** Print a value through a pointer.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int x = 42;
  int* p = &x;   // p holds the address of x
  cout << *p;    // 42 (dereference)
}
```

**Output:**
```text
42
```

**2.** Double a number through a reference.

```cpp
#include <iostream>
using namespace std;

void doubleIt(int& n)
{
  n *= 2;
}

int main()
{
  int x = 5;
  doubleIt(x);
  cout << x << "\n";
}
```

**Output:**
```text
10
```

**3.** A pointer is a *variable that stores an address*; it can be reassigned and can hold `nullptr`, so you must check it before use. A reference is an *alias* for an existing variable; it is bound at creation, cannot be reseated, and can never be null.

**4.** Swap through pointers.

```cpp
#include <iostream>
using namespace std;

void swap(int* a, int* b)
{
  int t = *a;
  *a = *b;
  *b = t;
}

int main()
{
  int x = 10, y = 20;
  swap(&x, &y);
  cout << x << ", " << y; // 20, 10
}
```

**Output:**
```text
20, 10
```

**5.** Allocate, fill, and release an array.

```cpp
#include <iostream>
using namespace std;

int main()
{
  int* arr = new int[3]{1, 2, 3};

  for (int i = 0; i < 3; i++)
    cout << arr[i] << " "; // 1 2 3

  delete[] arr;            // release the memory
}
```

**Output:**
```text
1 2 3
```

Use `delete[]` for arrays allocated with `new[]`. Forgetting it causes a **memory leak**.

## Chapter 7: Enums, Structs, and Unions

**1.** An `enum class` for traffic lights.

```cpp
#include <iostream>
using namespace std;

enum class Light { Red, Yellow, Green };

int main()
{
  Light c = Light::Red;
  if (c == Light::Red)
    cout << "stop";
  else if (c == Light::Green)
    cout << "go";
}
```

**Output:**
```text
stop
```

**2.** A `struct Book`.

```cpp
#include <iostream>
#include <string>
using namespace std;

struct Book
{
  string title;
  int pages;
};

int main()
{
  Book b{"C++", 200};
  cout << b.title << ", " << b.pages << " pages"; // C++, 200 pages
}
```

**Output:**
```text
C++, 200 pages
```

**3.** A `struct` stores **all** of its members at once, so it needs the sum of their sizes (plus padding). A `union` overlays its members in **one** shared block, so it needs only the size of the largest member — but only one member is meaningful at a time. Use a `struct` when the fields coexist; use a `union` when a value is exactly one of several alternative types (for example, a tagged variant).

**4.** Average of three students.

```cpp
#include <iostream>
#include <string>
using namespace std;

struct Student
{
  string name;
  double grade;
};

int main()
{
  Student s[3] = {{"Amina", 90}, {"Omar", 80}, {"Sara", 89}};

  double sum = 0;
  for (const auto& x : s)
    sum += x.grade;

  cout << "Average: " << sum / 3; // Average: 86.3333
}
```

**Output:**
```text
Average: 86.3333
```

**5.** Only one `union` member holds a value at a time.

```cpp
#include <iostream>
using namespace std;

int main()
{
  union U { int i; char c; };
  U u;

  u.i = 65;
  cout << "as int: " << u.i << "\n";   // 65

  u.c = 'Z';                           // overwrites the first byte
  cout << "as int after writing c: " << u.i << "\n"; // changed
}
```

**Output:**
```text
as int: 65
as int after writing c: 90
```

Writing `c` reuses the same storage, so the `int` value is no longer `65`. The exact number you see for `u.i` is implementation-defined, which is exactly why a `union` must be tracked with a separate tag.

## Chapter 8: Classes and Constructors

**1.** A `Car` class with a `print` method.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Car
{
public:
  string brand;
  int year;

  void print() { cout << brand << " (" << year << ")\n"; }
};

int main()
{
  Car c{"Toyota", 2020};
  c.print(); // Toyota (2020)
}
```

**Output:**
```text
Toyota (2020)
```

**2.** A constructor that sets both fields.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Car
{
public:
  string brand;
  int year;

  Car(string b, int y) : brand(b), year(y) {}

  void print() { cout << brand << " (" << year << ")\n"; }
};

int main()
{
  Car c("Toyota", 2020);
  c.print();
}
```

**Output:**
```text
Toyota (2020)
```

The member initializer list `: brand(b), year(y)` runs when the object is created.

**3.** Private fields with a public accessor.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Car
{
private:
  string brand;
  int year;

public:
  Car(string b, int y) : brand(b), year(y) {}

  string getBrand() const { return brand; }
  int    getYear()  const { return year; }
};

int main()
{
  Car c("Toyota", 2020);
  cout << c.getBrand() << " (" << c.getYear() << ")\n";
}
```

**Output:**
```text
Toyota (2020)
```

Outside code now calls `c.getBrand()` instead of touching `c.brand` directly.

**4.** A destructor that runs when the object is destroyed.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Car
{
public:
  string brand;
  Car(string b) : brand(b) {}

  ~Car() { cout << "gone: " << brand << "\n"; }
};

int main()
{
  Car c("Toyota");
} // prints: gone: Toyota
```

**Output:**
```text
gone: Toyota
```

**5.** Each object keeps its own field values.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Car
{
public:
  string brand;
  Car(string b) : brand(b) {}
};

int main()
{
  Car a("Toyota"), b("Ford");
  a.brand = "Honda";           // changes only a

  cout << a.brand << " / " << b.brand; // Honda / Ford
}
```

**Output:**
```text
Honda / Ford
```

## Chapter 9: Inheritance and Polymorphism

**1.** A base `Animal` and a derived `Dog`.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Animal
{
public:
  virtual string speak() { return "..."; }
};

class Dog : public Animal
{
public:
  string speak() override { return "Woof"; }
};

int main()
{
  Dog d;
  cout << d.speak(); // Woof
}
```

**Output:**
```text
Woof
```

**2.** A `virtual` method overridden in a derived class.

```cpp
#include <iostream>
using namespace std;

class Base
{
public:
  virtual void hello() { cout << "Base\n"; }
};

class Derived : public Base
{
public:
  void hello() override { cout << "Derived\n"; }
};

int main()
{
  Derived d;
  d.hello(); // Derived
}
```

**Output:**
```text
Derived
```

**3.** Calling through a base class pointer runs the derived method.

```cpp
#include <iostream>
using namespace std;

class Base
{
public:
  virtual void hello() { cout << "Base\n"; }
  virtual ~Base() = default;
};

class Derived : public Base
{
public:
  void hello() override { cout << "Derived\n"; }
};

int main()
{
  Base* p = new Derived;
  p->hello(); // Derived  (not Base)
  delete p;
}
```

**Output:**
```text
Derived
```

**4.** `Shape` with `Circle` and `Rectangle`.

```cpp
#include <iostream>
#include <cmath>
using namespace std;

class Shape
{
public:
  virtual double area() const = 0;
  virtual ~Shape() = default;
};

class Circle : public Shape
{
  double r;
public:
  Circle(double r) : r(r) {}
  double area() const override { return 3.14159 * r * r; }
};

class Rectangle : public Shape
{
  double w, h;
public:
  Rectangle(double w, double h) : w(w), h(h) {}
  double area() const override { return w * h; }
};

int main()
{
  Circle c(1.0);
  Rectangle r(2.0, 3.0);
  Shape* shapes[2] = { &c, &r };

  for (auto s : shapes)
    cout << s->area() << "\n"; // 3.14159 then 6
}
```

**Output:**
```text
3.14159
6
```

**5.** Give the base class a `virtual` destructor.

```cpp
#include <iostream>
using namespace std;

class Shape
{
public:
  virtual ~Shape() = default;   // important
};

class Circle : public Shape
{
public:
  ~Circle() { cout << "Circle destroyed\n"; }
};

int main()
{
  Shape* p = new Circle();
  delete p;   // calls ~Circle() then ~Shape()
}
```

**Output:**
```text
Circle destroyed
```

Without `virtual`, `delete basePtr` on a derived object would invoke only the base destructor, leaving the derived part undestroyed — undefined behavior. A `virtual` destructor makes the correct destructor run for the actual object type.

## Chapter 10: Static

**1.** A static counter of created objects.

```cpp
#include <iostream>
using namespace std;

class Thing
{
  static int count;      // shared by all objects
public:
  Thing() { count++; }
  static int howMany() { return count; }
};

int Thing::count = 0;    // define the static member

int main()
{
  Thing a, b, c;
  cout << Thing::howMany(); // 3
}
```

**Output:**
```text
3
```

**2.** A static local variable called three times.

```cpp
#include <iostream>
using namespace std;

void counter()
{
  static int n = 0;  // initialized once
  n++;
  cout << n << " ";
}

int main()
{
  counter(); // 1
  counter(); // 2
  counter(); // 3
}
```

**Output:**
```text
1 2 3
```

**3.** A **normal field** exists separately inside every object, so each object has its own copy. A **static field** belongs to the class itself — there is exactly one copy shared by all objects, and it can be reached without creating an object (`ClassName::field`).

**4.** A static method returning how many objects exist.

```cpp
#include <iostream>
using namespace std;

class Widget
{
  static int count;
public:
  Widget() { count++; }
  static int created() { return count; }   // no 'this' allowed
};

int Widget::count = 0;

int main()
{
  Widget a, b;
  cout << Widget::created(); // 2
}
```

**Output:**
```text
2
```

**5.** Each function has its own static local copy.

```cpp
#include <iostream>
using namespace std;

void first()
{
  static int n = 0;
  n++;
  cout << "first=" << n << " ";
}

void second()
{
  static int n = 0;
  n++;
  cout << "second=" << n << " ";
}

int main()
{
  first();  first();  first(); // first=1 first=2 first=3
  second();                    // second=1
}
```

**Output:**
```text
first=1 first=2 first=3 second=1
```

`first()`'s counter never affects `second()`'s.

## Chapter 11: Namespaces and Constants

**1.** Two namespaces each defining `greet`.

```cpp
#include <iostream>
using namespace std;

namespace english { void greet() { cout << "Hello"; } }
namespace arabic  { void greet() { cout << "Marhaba"; } }

int main()
{
  english::greet();  // Hello
  cout << " / ";
  arabic::greet();   // Marhaba
}
```

**Output:**
```text
Hello / Marhaba
```

**2.** A `const double pi` used in a calculation.

```cpp
#include <iostream>
using namespace std;

const double pi = 3.14159;

int main()
{
  double r = 2.0;
  cout << "area = " << pi * r * r; // area = 12.5664
}
```

**Output:**
```text
area = 12.5664
```

**3.** A `constexpr` square function.

```cpp
#include <iostream>
using namespace std;

constexpr int square(int n) { return n * n; }

static_assert(square(4) == 16);

int main()
{
  cout << square(4) << "\n";
}
```

**Output:**
```text
16
```

**4.** Two namespaces both defining `greet()` with `using namespace`.

```cpp
namespace A { void greet() { } }
namespace B { void greet() { } }

using namespace A;
using namespace B;

int main()
{
  greet(); // error: ambiguous, A::greet and B::greet both match
}
```

`g++` then reports:

```text
main.cpp: In function 'int main()':
main.cpp:9:8: error: call of overloaded 'greet()' is ambiguous
    9 |   greet();
      |   ~~~~~^~
main.cpp:1:20: note: candidate: 'void A::greet()'
    1 | namespace A { void greet() { } }
      |                    ^~~~~
main.cpp:2:20: note: candidate: 'void B::greet()'
    2 | namespace B { void greet() { } }
      |                    ^~~~~
```

The compiler cannot choose between two equally good candidates. This is why `using namespace` is risky at global scope — prefer qualified names (`A::greet()`), or import only in a narrow scope.

**5.** A `constexpr` array size.

```cpp
#include <iostream>
using namespace std;

constexpr int N = 5;

int main()
{
  int a[N] = {1, 2, 3, 4, 5};   // N must be a constant expression

  for (int i = 0; i < N; i++)
    cout << a[i] << " ";
}
```

**Output:**
```text
1 2 3 4 5
```

`N` is known at compile time, so the compiler can size the array.

## Chapter 12: Type Conversions and Smart Pointers

**1.** Convert a `double` to an `int`.

```cpp
#include <iostream>
using namespace std;

int main()
{
  double x = 3.9;
  int n = static_cast<int>(x);   // truncates toward zero

  cout << x << " -> " << n;      // 3.9 -> 3
}
```

**Output:**
```text
3.9 -> 3
```

**2.** A `unique_ptr<int>`.

```cpp
#include <iostream>
#include <memory>
using namespace std;

int main()
{
  auto p = make_unique<int>(5);
  cout << *p;      // 5
}                  // memory released automatically here
```

**Output:**
```text
5
```

**3.** Use `unique_ptr` when **one** owner manages the object — it is cheapest and cannot be copied. Use `shared_ptr` when **several** owners must share lifetime responsibility, because the object is only deleted when the last `shared_ptr` is destroyed. Reach for `shared_ptr` only when ownership really is shared; otherwise `unique_ptr` is the better default.

**4.** Integer division promoted to floating point.

```cpp
#include <iostream>
using namespace std;

int main()
{
  cout << 5 / 2;                      // 2 (integer division)
  cout << static_cast<double>(5) / 2;  // 2.5
}
```

**Output:**
```text
22.5
```

**5.** A `dynamic_cast` that is checked for `nullptr`.

```cpp
#include <iostream>
using namespace std;

class Base { public: virtual ~Base() = default; };
class Derived : public Base { public: int extra = 7; };

int main()
{
  Base* p = new Base;
  Derived* d = dynamic_cast<Derived*>(p);

  if (d == nullptr)
    cout << "cast failed, object is not a Derived";  // this runs
  else
    cout << d->extra;

  delete p;
}
```

**Output:**
```text
cast failed, object is not a Derived
```

A failed `dynamic_cast` on a pointer returns `nullptr` instead of crashing, so always check it. (The class must be polymorphic — have at least one `virtual` member — for `dynamic_cast` to work.)

## Chapter 13: Operator Overloading and Conversions

**1.** Overload `+` for a `Point`.

```cpp
#include <iostream>
using namespace std;

class Point
{
public:
  int x, y;
  Point(int x, int y) : x(x), y(y) {}

  Point operator+(const Point& p) const
  {
    return Point(x + p.x, y + p.y);
  }
};

int main()
{
  Point a(1, 2), b(3, 4);
  Point c = a + b;
  cout << c.x << ", " << c.y; // 4, 6
}
```

**Output:**
```text
4, 6
```

**2.** Overload `==`.

```cpp
#include <iostream>
using namespace std;

class Point
{
public:
  int x, y;
  Point(int x, int y) : x(x), y(y) {}

  bool operator==(const Point& p) const
  {
    return x == p.x && y == p.y;
  }
};

int main()
{
  Point a(1, 2), b(1, 2);
  cout << boolalpha << (a == b); // true
}
```

**Output:**
```text
true
```

**3.** Operators should keep their **intuitive meaning**. Overloading `+` to subtract, or `==` to compare something unrelated, makes code misleading and hard to maintain. Overload only when the new behavior matches what a reader already expects, keep the signature natural (usually a `const` member returning by value), and avoid overloading operators that are rarely overloaded (`&&`, `||`, `,`) because they lose their usual short-circuit behavior.

**4.** Overload `<<` so `cout << p` works. It must be a free function (usually a `friend`) returning `ostream&`.

```cpp
#include <iostream>
using namespace std;

class Point
{
public:
  int x, y;
  Point(int x, int y) : x(x), y(y) {}

  friend ostream& operator<<(ostream& os, const Point& p)
  {
    return os << "(" << p.x << ", " << p.y << ")";
  }
};

int main()
{
  Point p(1, 2);
  cout << p; // (1, 2)
}
```

**Output:**
```text
(1, 2)
```

Returning `ostream&` allows chaining: `cout << a << b`.

**5.** Unary `-` to negate a `Point`.

```cpp
#include <iostream>
using namespace std;

class Point
{
public:
  int x, y;
  Point(int x, int y) : x(x), y(y) {}

  Point operator-() const
  {
    return Point(-x, -y);
  }
};

int main()
{
  Point p(1, 2);
  Point n = -p;
  cout << n.x << ", " << n.y; // -1, -2
}
```

**Output:**
```text
-1, -2
```

## Chapter 14: Templates and Headers

**1.** A template function returning the larger value.

```cpp
#include <iostream>
using namespace std;

template<typename T>
T maxValue(T a, T b)
{
  return a > b ? a : b;
}

int main()
{
  cout << maxValue(3, 7)       << "\n"; // 7
  cout << maxValue(2.5, 1.25)  << "\n"; // 2.5
}
```

**Output:**
```text
7
2.5
```

**2.** A header/source pair.

`add.h` — the declaration:

```cpp
#pragma once

int add(int a, int b);
```

`add.cpp` — the definition:

```cpp
#include "add.h"

int add(int a, int b)
{
  return a + b;
}
```

`main.cpp` — the use:

```cpp
#include <iostream>
#include "add.h"
using namespace std;

int main()
{
  cout << add(2, 3); // 5
}
```

Build them together: `g++ -std=c++20 main.cpp add.cpp -o app`

**Output:**
```text
5
```

**3.** A `requires` constraint.

```cpp
#include <iostream>
#include <concepts>
using namespace std;

template<typename T>
requires std::integral<T>
T twice(T a) { return a * 2; }

int main()
{
  cout << twice(21)    << "\n"; // 42
  // twice(2.5);                // error: double is not std::integral
}
```

**Output:**
```text
42
```

The compiler now rejects a `double` argument with a clear message at the call site.

**4.** A class template `Box<T>`.

```cpp
#include <iostream>
using namespace std;

template<typename T>
class Box
{
  T value;
public:
  Box(T v) : value(v) {}
  T get() const { return value; }
};

int main()
{
  Box<int>    a(42);
  Box<string> b("hi");
  cout << a.get() << " " << b.get(); // 42 hi
}
```

**Output:**
```text
42 hi
```

**5.** A `Stack<T>` backed by `vector<T>`.

```cpp
#include <iostream>
#include <vector>
#include <string>
using namespace std;

template<typename T>
class Stack
{
  vector<T> data;
public:
  void push(const T& v) { data.push_back(v); }
  const T& top() const  { return data.back(); }
  void pop()            { data.pop_back(); }
  bool empty() const    { return data.empty(); }
};

int main()
{
  Stack<int> s;
  s.push(1);
  s.push(2);
  cout << s.top() << "\n"; // 2

  Stack<string> t;
  t.push("hello");
  cout << t.top();         // hello
}
```

**Output:**
```text
2
hello
```

One definition works for every element type.

## Chapter 15: Preprocessor and Exception Handling

**1.** Throw when a number is negative.

```cpp
#include <iostream>
#include <stdexcept>
using namespace std;

void check(int n)
{
  if (n < 0)
    throw runtime_error("negative number");
}

int main()
{
  try {
    check(-1);
  } catch (const runtime_error& e) {
    cout << e.what() << "\n";
  }
}
```

**Output:**
```text
negative number
```

(The `try`/`catch` in `main` is just there so we can see the message; the exercise's core is the `throw` inside `check`.)

**2.** Catch and print a friendly message.

```cpp
#include <iostream>
#include <stdexcept>
using namespace std;

void check(int n)
{
  if (n < 0)
    throw runtime_error("negative number");
}

int main()
{
  try
  {
    check(-5);
    cout << "this line is skipped";
  }
  catch (const exception& e)
  {
    cout << "Error: " << e.what(); // Error: negative number
  }
}
```

**Output:**
```text
Error: negative number
```

**3.** A `#define` constant.

```cpp
#include <iostream>
using namespace std;

#define PI 3.14

int main()
{
  cout << PI; // 3.14
}
```

**Output:**
```text
3.14
```

**4.** Print only when `DEBUG` is defined.

```cpp
#include <iostream>
using namespace std;

#define DEBUG

int main()
{
#ifdef DEBUG
  cout << "debug mode is on\n";
#endif
  cout << "normal output";
}
```

**Output:**
```text
debug mode is on
normal output
```

Delete (or comment out) `#define DEBUG` and the first line disappears — handy for temporary logging that costs nothing in a release build.

**5.** A `SQUARE` macro.

```cpp
#include <iostream>
using namespace std;

#define SQUARE(x) ((x) * (x))

int main()
{
  cout << SQUARE(5)     << "\n"; // 25
  cout << SQUARE(1 + 2) << "\n"; // 9, not 7
}
```

**Output:**
```text
25
9
```

`SQUARE(1 + 2)` expands to `((1 + 2) * (1 + 2))` = `3 * 3` = **9**. Because a macro is pure text substitution, the argument is evaluated twice. Always fully parenthesize macro parameters — and for real code prefer an `inline` or `constexpr` function, which evaluates its argument once.
