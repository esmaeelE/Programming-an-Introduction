# Inheritance and Polymorphism

![Inheritance and Polymorphism banner showing a base class with derived classes](images/banner-09.svg)

*Inheritance shares a common interface; polymorphism selects the right behavior at runtime.*

This chapter explains how `classes` relate through inheritance and how behavior can be overridden.

Inheritance allows a `class` to acquire the members of another `class`. In the following example, `Square` inherits from `Rectangle`. This is specified after the `class` name by using a colon followed by the `public` keyword and the name of the `class` to inherit from.

![Diagram showing Student inheriting from Person](images/fig-inheritance.svg)

*A derived class inherits members from its base class and can add its own.*

```cpp
class Rectangle
{
public:
  int x, y;
  int getArea() { return x * y; }
};

class Square : public Rectangle {};
```

`Rectangle` here becomes a base `class` of `Square`, which in turn becomes a derived `class` of `Rectangle`. In addition to its own members, `Square` gains all accessible members in `Rectangle`, except for its constructors and destructor.

## Upcasting

An object can be upcast to its base `class`, because it contains everything that the base `class` contains. An upcast is performed by assigning the object to either a reference or a pointer of its base `class` type. In the following example, a `Square` object is upcast to `Rectangle`. When using `Rectangle`’s interface, the `Square` object will be viewed as a `Rectangle`, so only `Rectangle`’s members can be accessed.

```cpp
Square s;
Rectangle& r = s;  // reference upcast
Rectangle* p = &s; // pointer upcast
```

A derived `class` can be used anywhere a base `class` is expected. For example, a `Square` object can be passed as an argument to a function that expects a `Rectangle` object. The derived object will then implicitly be upcast to its base type.

```cpp
void setXY(Rectangle& r)
{
  r.x = 2;
  r.y = 3;
}

int main()
{
  Square s;
  setXY(s);
}
```

## Downcasting

A `Rectangle` reference or pointer that points to a `Square` object can be downcast back to a `Square` object. This downcast has to be made explicit since downcasting an actual `Rectangle` to a `Square` is not allowed and may crash the program at runtime.

```cpp
Square& a = static_cast<Square&>(r); // reference downcast
Square* b = static_cast<Square*>(p); // pointer downcast
```

## Constructor Inheritance

To make sure the fields in the base `class` are properly initialized, the parameterless constructor of the base `class` is automatically called when an object of the derived `class` is created.

```cpp
#include <iostream>
using namespace std;
class B1
{
public:
  int x;
  B1() : x(5) {}
};

class D1 : public B1 {};

int main()
{
  D1 d; // calls parameterless constructors of D1 and B1
  cout << d.x; // "5"
}
```

If there is no default constructor in the base `class`, the derived `class` must call an appropriate base `class` constructor. The call to the base constructor can be made explicitly from the derived constructor by placing it in the constructor’s initializer list. This allows arguments to be passed along to the base constructor.

```cpp
class B2
{
public:
  int x;
  B2(int a) : x(a) {}
};
class D2 : public B2
{
public:
  D2(int i) : B2(i) {} // call base constructor
};
```

An alternative solution in this case is to inherit the constructor. As of C++11, this can be done through a `using` statement.

```cpp
class D2 : public B2
{
public:
  using B2::B2; // inherit all constructors from B2
  int y { 0 };
};

int main()
{
  D2 d(3); // call inherited B2 constructor
  cout << d.x; // "3"
}
```

The base `class` constructor cannot initialize fields defined in the derived `class`. Therefore, any fields declared in the derived `class` should be given an initial value. This is done here using the uniform notation.

## Multiple Inheritance

C++ allows a derived `class` to inherit from more than one base `class`. This is called multiple inheritance. The base `classes` are then specified in a comma-separated list.

```cpp
class Person {};
class Employee {};

class Teacher : public Person, public Employee {};
```

Multiple inheritance is not commonly used since most real-world relationships can be better described by single inheritance. It also tends to significantly increase the complexity of the code.

## Overriding

![Figure showing virtual dispatch choosing Derived::speak through a Base pointer](images/fig-overriding.svg)

*With `virtual`/`override`, a call through a base pointer dispatches to the derived object’s actual implementation.*

A method in a derived `class` can redefine a base `class` method to give it a new implementation.

## Hiding Derived Members

In the following example, `Rectangle`’s `getArea` method is redeclared in `Triangle` with the same signature. The signature includes the name, parameter list, and return type of the method.

```cpp
class Rectangle
{
public:
  int x, y;
  Rectangle(int x, int y) : x(x), y(y) {}
  double getArea() { return x * y; }
};
class Triangle : public Rectangle
{
public:
  Triangle(int a, int b) : Rectangle(a, b) {}
  double getArea() { return x * y / 2; }
};
```

If a `Triangle` object is created and the `getArea` method is invoked, then `Triangle`’s version of the method will be called.

```cpp
Triangle t { 2, 3 }; // uniform initialization
t.getArea(); // 3 (2*3/2) calls Triangle's version
```

However, if the `Triangle` is upcast to a `Rectangle`, then `Rectangle`’s version will be called instead.

```cpp
Rectangle& r = t; // upcast
r.getArea(); // 6 (2*3) calls Rectangle's version
```

That is because the redefined method has only hidden the inherited method. `Triangle`’s version is visible to `Triangle` and its descendants, but not when the object is accessed through the base `class` interface.

## Overriding Derived Members

To redefine a method in a derived `class`—a process called overriding—declare the method with the `virtual` modifier in the base `class`. That modifier allows derived classes to replace the base implementation.

A method declared with `virtual` is called a [virtual function](glossary.md#virtual-function), and it is what makes runtime polymorphism possible: the compiler cannot know which version will run until the program is executing. Each class carries a hidden dispatch table called a [vtable](glossary.md#vtable), and a `virtual` call resolves its target by looking up that table at run time — that lookup is the small runtime cost C++ pays for polymorphism.

```cpp
class Rectangle
{
public:
  int x, y;
  virtual double getArea() { return x * y; }
};
```

Calling the `getArea` method from `Rectangle`’s interface will now invoke `Triangle`’s implementation. This is called polymorphism—when a method call causes a different method to be executed depending on the type of object that invokes the method. Polymorphism requires the use of references or pointers.

```cpp
Triangle t { 2, 3 };
Rectangle& r = t;
r.getArea(); // 3 (2*3/2) calls Triangle's version
```

C++11 added the `override` specifier, which indicates that a method is intended to replace an inherited method. Using this specifier allows the compiler to check that there is a `virtual` method with that same signature. This prevents the possibility of accidentally creating a new `virtual` method in a derived `class`. It is recommended that you always include this specifier when overriding methods.

```cpp
class Triangle : public Rectangle
{
public:
  virtual double getArea() override { return x * y / 2; }
};
```

Another specifier introduced in C++11 is `final`. This specifier prevents a `virtual` method from being overridden in derived `classes`. It also prevents derived `classes` from using that same method signature.

```cpp
class Base
{
  virtual void foo() final {}
};
class Derived : public Base
{
  void foo() {} // error: Base::foo marked as final
};
```

The `final` specifier can also be applied to a `class` to prevent any `class` from inheriting it.

```cpp
class B final {};
class D : B {}; // error: B marked as final
```

## Base Class Scoping

It is still possible to access a redefined method from a derived `class` by typing the `class` name followed by the scope resolution operator. This is called base `class` scoping and can be used to allow access to redefined methods that are any number of levels deep in the `class` hierarchy.

```cpp
class Triangle : public Rectangle
{
public:
  Triangle(int a, int b) { x = a; y = b; }
  double getArea() override { return Rectangle::getArea() / 2; }
};
```

## Pure Virtual Functions

Sometimes a base `class` knows that every derived `class` must implement a certain method, but it cannot provide a sensible default. In that case, declare the method as a pure `virtual` function by assigning it the value zero; this forces each derived `class` to supply its own implementation.

```cpp
class Shape
{
public:
  virtual double getArea() = 0; // pure virtual function
};
```

A `class` with one or more pure `virtual` functions is called an [abstract](glossary.md#abstract-class) `class` since it is incomplete and therefore cannot be instantiated. Abstract `classes` are mainly used for upcasting, so that derived `classes` can use the interface through a pointer or reference type.

```cpp
#include <iostream>
using namespace std;

class Shape
{
public:
  virtual double getArea() = 0;   // abstract: every shape must implement this
};

class Rectangle : public Shape
{
public:
  int x = 1, y = 2;
  virtual double getArea() override { return x * y; }
};

void printArea(Shape& s) {
  cout << s.getArea();
}

int main()
{
  Rectangle r;
  printArea(r); // "2"
}
```

A `class` consisting of only pure `virtual` functions is known as an interface. Such a `class` is functionally the same as an interface in other languages such as C# or Java.

## Access Levels

![Figure showing public, protected, and private access bands and who can reach them](images/fig-access.svg)

*Access specifiers control visibility: `public` is open, `protected` is for derived `classes`, `private` is `class`-only.*

Every `class` member has an accessibility level that determines where the member will be visible. There are three of them available in C++: `public`, `protected`, and `private`. The default access level for `class` members is `private`. To change the access level for a section of a `class`, an access modifier is used, followed by a colon. Every field or method that comes after this label will have the specified access level, until another access level is set or the `class` declaration ends.

```cpp
class MyClass
{
  int myPrivate;
public:
  int myPublic;
  void publicMethod();
};
```

## Private Access

All members, regardless of their access level, are accessible in the `class` in which they are declared, which is called the enclosing `class`. This is the only place where `private` members can be accessed.

```cpp
class MyClass
{
  // Unrestricted access
public: int myPublic;

  // Defining or derived class only
protected: int myProtected;

  // Defining class only
private: int myPrivate;

  void test()
  {
    myPublic = 0; // allowed
    myProtected = 0; // allowed
    myPrivate = 0; // allowed
  }
};
```

## Protected Access

A `protected` member can also be accessed from inside a derived `class`, but it cannot be reached from an unrelated `class`.

```cpp
class MyChild : public MyClass
{
  void test()
  {
    myPublic = 0; // allowed
    myProtected = 0; // allowed
    myPrivate = 0; // inaccessible
  }
};
```

## Public Access

Public access gives unrestricted access from anywhere in the code.

```cpp
class OtherClass
{
  void test(MyClass& c)
  {
    c.myPublic = 0; // allowed
    c.myProtected = 0; // inaccessible
    c.myPrivate = 0; // inaccessible
  }
};
```

## Access Level Guideline

As a guideline, when choosing an access level, it is generally best to use the most restrictive level possible. This is because the more places a member can be accessed, the more places it can be accessed incorrectly, which makes the code harder to debug. Using restrictive access levels will also make it easier to modify the `class` without breaking the code for any other programmers using that `class`. When coding in the real world, fields should always be `private` and only exposed through `public` or `protected` getter and setter methods. This makes it easier to ensure that fields are accessed correctly, as the setter can check that the assigned value is valid for the specific field. By leaving out either the getter or setter method, a field may also be restricted to only write or read access from outside the `class`.

```cpp
class Person
{
private:
  int age;
public:
  // Setter
  void setAge(int a)
  {
    if (a > 200) age = 200;
    else if (a < 0) age = 0;
    else age = a;
  }
  // Getter
  int getAge()
  {
    return age;
  }
};
```

## Friend Classes and Functions

A `class` can be allowed to access the `private` and `protected` members of another `class` by declaring that `class` a `friend`. This is done by using the `friend` modifier. The `friend` is allowed to access all members in the `class` where the `friend` is defined, but not the other way around.

```cpp
class MyClass
{
  int myPrivate;
  // Give OtherClass access
  friend class OtherClass;
};
class OtherClass
{
  void test(MyClass& c) {
    c.myPrivate = 0; // allowed
  }
};
```

Likewise, a method of another `class` may be marked as a `friend` to allow it to access all members in the defining `class`.

```cpp
class MyClass;
class OtherClass
{
public:
  void test(MyClass& c);
  void test2(MyClass& c);
};
class MyClass
{
  int myPrivate;
  friend void OtherClass::test(MyClass&);
};

void OtherClass::test(MyClass& c) {
  c.myPrivate = 0; // allowed
}

void OtherClass::test2(MyClass& c) {
  c.myPrivate = 0; // not allowed
}
```

A global function can also be declared as a `friend` to a `class` in order to gain the same level of access.

```cpp
class MyClass
{
  int myPrivate;

  // Give myFriend access
  friend void myFriend(MyClass& c);
};

void myFriend(MyClass& c) {
  c.myPrivate = 0; // allowed
}
```

## Public, Protected, and Private Inheritance

When a `class` is inherited, the access level of the inherited members can be changed. Public inheritance allows all members to keep their original access level. Protected inheritance reduces the access of `public` members to `protected`. Private inheritance restricts all inherited members to `private` access.

```cpp
class MyChild : private MyClass
{
  // myPublic is private
  // myProtected is private
  // myPrivate is private
};
```

Private is the default inheritance level, although `public` inheritance is the one that is nearly always used.

## Example: Inheritance in Practice

```cpp
#include <iostream>
#include <string>
using namespace std;

class Person {
public:
  string name;
  void introduce() { cout << "Hi, I am " << name << "\n"; }
};

class Student : public Person {
public:
  int year = 1;
  void study() { cout << name << " is studying in year " << year << "\n"; }
};

int main() {
  Student s;
  s.name = "Amina";
  s.introduce();
  s.study();
}
```
## What You Learned

- Inheritance lets a derived class reuse/extend a base class.
- `virtual` functions enable runtime polymorphism.
- Use base pointers/references to work with derived objects safely.

## Exercises

1. Create a base class `Animal` and a derived class `Dog` with a `speak()` method. *(Hint: `class Dog : public Animal`.)*
2. Add a `virtual` method and override it in a derived class. *(Hint: `virtual void speak()`.)*
3. Call the method through a base class pointer. *(Expected: derived method runs when virtual.)*
4. Create `Shape` with derived `Circle` and `Rectangle`, each with `virtual double area()`. *(Expected: `area()` through a `Shape*` returns the right value.)*
5. Give the base class a `virtual` destructor and explain why. *(Hint: `virtual ~Shape()`.)*
