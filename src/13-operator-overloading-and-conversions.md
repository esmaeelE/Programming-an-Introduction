# Operator Overloading and Conversions

![Operator Overloading and Conversions banner showing operator+ combining two values](images/banner-13.svg)

*Operator overloading lets user-defined types work with familiar syntax like `+` or `==`.*

This chapter explains how to customize operators and define conversions for your own types.

Operator overloading allows operators to be redefined and used where one or both of the operands are of a user-defined `class`. When it’s done correctly, this can simplify the code and make user-defined types as easy to use as the primitive types. In the following example, there is a `class` called `MyNum` with an integer field and a constructor for setting that field. The `class` also has a method that adds two `MyNum` objects and returns the result as a new object.

![Diagram showing operator + combining two objects into a result](images/fig-operator-overload.svg)

*Overloaded operators let custom types use familiar syntax.*

```cpp
class MyNum
{
  int val;
public:
  MyNum(int i) : val(i) {}

  MyNum add(const MyNum& a) const {
    return MyNum(val + a.val);
  }
};
```

As seen here, two `MyNum` instances can be added together using this method.

```cpp
MyNum a = MyNum(10),
  b = MyNum(5);
MyNum c = a.add(b);
```

## Binary Operator Overloading

Operator overloading provides a more natural syntax for the same operation. To [overload](glossary.md#overload) the addition operator, replace the method name with the `operator` keyword followed by `+` (the space is optional).

```cpp
MyNum operator + (const MyNum& a) const {
  return MyNum(val + a.val);
}
```

Since the `class` now overloads the addition sign, this operator can be used to perform the needed calculation.

```cpp
MyNum c = a + b;
```

Remember that the operator is only an alternative syntax for calling the actual method.

```cpp
MyNum d = a.operator+(b);
```

![Diagram showing that a + b is the same call as a.operator+(b)](images/fig-operator-method.svg)

*Operator syntax is sugar over an ordinary member function.*

## Unary Operator Overloading

Addition is a binary operator because it takes two operands. The first operand is the object from which the method is called, and the second is passed to the method. When overloading a unary operator, such as prefix increment (`++`), no method parameter is needed because the operator affects only the object itself.

For unary operators, returning a reference to the same type is usually preferred, so the result refers to the same (modified) object.

```cpp
// Increment prefix
MyNum& operator++()
{
  ++val;
  return *this;
}
```

Postfix increment/decrement should return by value, because they must return the object's previous state. The unused `int` parameter distinguishes postfix from prefix operators.

```cpp
// Increment postfix
MyNum operator++(int)
{
  MyNum t = MyNum(val);
  ++val;
  return t;
}
```

## Comparison Operator Overloading

The three-way comparison operator (`<=>`) was added in C++20 to simplify overloading comparison operators. It can return ordering categories such as `std::strong_ordering`.

```cpp
#include <compare> // std::strong_ordering

class Length
{
public:
  int i;
  std::strong_ordering operator<=>(const Length& right) const {
    return i <=> right.i;
  }
};
```

With this defined, the compiler can generate relational comparisons.

```cpp
int main()
{
  Length n1 { 1 }, n2 { 2 };
  bool b = n1 < n2; // true
}
```

The following example inspects the result of `<=>`:

```cpp
#include <compare>
#include <iostream>
using namespace std;

int main()
{
  int x = 5;
  auto result = x <=> 0;
  if (result > 0) { // true
    cout << "5 > 0";
  }
}
```

If `operator==` is defined, the compiler can also generate `!=`.

```cpp
class Length
{
public:
  int i;
  bool operator==(const Length& other) const {
    return i == other.i;
  }
};

int main()
{
  Length m1 { 1 }, m2 { 2 };
  bool b1 = m1 == m2; // false
  bool b2 = m1 != m2; // true
}
```

In C++20, comparisons can also be defaulted, letting the compiler generate them.

```cpp
#include <compare>

class Point
{
  int x, y;
public:
  Point(int x, int y) : x(x), y(y) {}
  auto operator<=>(const Point&) const = default;
};

int main()
{
  Point p1 { 1, 10 }, p2 { 2, 0 };
  bool b = p1 < p2; // true (p1.x < p2.x)
}
```

## Overloadable Operators

C++ allows overloading almost all operators in the language. As can be seen in the following table, most operators are of the binary type. Only a few of them are unary, and some special operators cannot be categorized as either. There are also some operators that cannot be overloaded at all.

| Category | Operators |
|---|---|
| Binary operators | `+ - * / % = += -= *= /= %= &= ^= \|= <<= >>= == != > < >= <= <=> & \| ^ << >> && \|\| -> ->* ,` |
| Unary operators | `+ - ! ~ & * ++ --` |
| Special operators | `( ) [ ] delete new` |
| Not overloadable | `. .* :: ?: # ## sizeof typeid alignof noexcept` |

## Custom Conversions

![Figure comparing implicit conversion with an explicit static_cast](images/fig-conversions.svg)

*Implicit conversions happen automatically when safe; explicit casts make the programmer’s intent visible.*

Custom type conversions can be defined to allow an object to be constructed from or converted to another type. In the following example, there is a `class` called `MyNum` with a single integer field. With conversion constructors, it is possible to allow integer types to be implicitly converted to this object’s type.

```cpp
class MyNum
{
  int value;
};
```

## Implicit Conversion Constructor

For this type of conversion to work, a constructor needs to be added that takes a single parameter of the desired type, in this case an `int`.

```cpp
class MyNum
{
public:
  MyNum(int i) : value(i) {}
private:
  int value;
};
```

When an integer is assigned to an object of `MyNum` type, this constructor will implicitly be called to perform the type conversion.

```cpp
MyNum a = 5; // implicit conversion
```

This means that any constructor that takes exactly one argument can be used both for constructing objects and for performing implicit type conversions to that object type.

```cpp
MyNum b(5); // object construction
MyNum c = 5; // implicit conversion
```

These conversions will work not only for the specific parameter type but also for any type that can be implicitly converted to it. For example, a `char` can be implicitly converted to an `int` and can therefore be converted into a `MyNum` object as well.

```cpp
MyNum d = 'H'; // implicit conversion (char->int->MyNum)
```

When using braced initializers, even constructors with multiple parameters can be converting constructors. In the following example, an integer list is implicitly converted to a `Point`.

```cpp
class Point
{
public:
  Point(int x, int y) : x(x), y(y) {}
private:
  int x, y;
};

int main()
{
  Point p = { 1, 2 };
}
```

## Explicit Conversion Constructor

To help prevent potentially unintended object type conversions, it is possible to disable the implicit use of converting constructors. The `explicit` constructor modifier is then applied, which specifies that the constructor may only be used for object construction and not for type conversion.

```cpp
class MyNum
{
public:
  int value;
  explicit MyNum(int i) { value = i; }
};
```

The `explicit` constructor syntax or an `explicit` conversion must be used when creating an object of this type.

```cpp
MyNum a = 5; // error
MyNum b(5); // allowed
MyNum c = MyNum(5); // allowed
MyNum d = static_cast<MyNum>(5); // allowed
```

## Conversion Operators

Custom conversion operators allow conversions to be specified in the other direction: from the object’s type to another type. The `operator` keyword is then used, followed by the target type, a set of parentheses, and a method body. The body returns a value of the target type, in this case an `int`.

```cpp
class MyNum
{
public:
  int value;
  operator int() { return value; }
};
```

When objects of this `class` are evaluated in an `int` context, this conversion operator will be called to perform the type conversion.

```cpp
MyNum a { 5 };
int i = a; // 5
```

## Explicit Conversion Operators

The C++11 standard added `explicit` conversion operators to the language. Similar to `explicit` constructors, the inclusion of the `explicit` keyword prevents the conversion operator from being implicitly called.

```cpp
class True
{
public:
  explicit operator bool() const {
    return true;
  }
};
```

This `class` provides a Boolean value, and the `explicit` keyword prevents its objects from mistakenly being used in a mathematical context through the `bool` conversion operator. In the next example, the first comparison results in a compilation error since the `bool` conversion operator cannot be implicitly called. The second comparison is allowed because the conversion operator is explicitly called through the type cast.

```cpp
True a, b;
if (a == b) {} // error
if (static_cast<bool>(a) == static_cast<bool>(b)) {} // allowed
```

Contexts requiring a `bool` value, such as the condition for an `if` statement, count as explicit conversions.

```cpp
if (a) {} // allowed
```
## What You Learned

- Operator overloading lets custom types work with familiar operators.
- Overload operators when it makes code clearer and natural.
- Conversion operators/constructors control type conversions.

## Exercises

1. Create a `Point` class and overload `+` to add two points. *(Expected: (1,2)+(3,4) = (4,6).)*
2. Overload `==` for a small class and test it. *(Hint: compare fields.)*
3. Explain why operator overloading should be used carefully. *(Hint: keep meaning intuitive.)*
4. Overload `<<` so `cout << p` prints a `Point`. *(Hint: a `friend` function returning `ostream&`.)*
5. Overload the unary `-` to negate a `Point`. *(Expected: `-Point(1,2)` gives `(-1,-2)`.)*
