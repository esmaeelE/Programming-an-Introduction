# Classes and Constructors

![Classes and Constructors banner showing a class box with fields and methods](images/banner-08.svg)

*A `class` bundles data and the operations on that data into one type.*

This chapter covers defining `classes` and initializing objects safely with constructors.

A `class` is a blueprint used to create objects. To define a `class`, you use the keyword `class` followed by a name, a code block, and a semicolon. A common naming convention for `classes` is to use mixed case, meaning that each word is initially capitalized.

```cpp
class MyRectangle {};
```

Class members can be declared inside the `class`; the two main kinds are fields and methods. Fields are variables that hold the object's state. Methods are functions that define what the object can do.

```cpp
class MyRectangle
{
  int x, y;
};
```

## Class Methods

A method is normally declared inside the `class` and defined after the `class` definition. Outside the `class`, the method name must be prefixed with the `class` name and the scope resolution operator to show which `class` it belongs to.

```cpp
class MyRectangle
{
  int x, y;
  int getArea();
};

int MyRectangle::getArea() { return x * y; }
```

## Inline Methods

If a method is short, you can define it with the `inline` keyword. In modern C++, `inline` mainly allows the same function definition to appear in multiple translation units (a common case for headers); the compiler makes its own optimization/inlining decisions.

```cpp
inline int MyRectangle::getArea() { return x * y; }
```

A more convenient way is to define the method inside the `class` definition. A method defined inside the `class` is implicitly inline, which makes it safe to place in a header.

```cpp
class MyRectangle
{
  int x, y;
  int getArea() { return x * y; }
};
```

## Object Creation

The `class` definition is now complete. To use it, create an object of the `class`, also called an [instance](glossary.md#instance). This can be done in the same way that variables are declared.

![Diagram showing one class used to create multiple objects](images/fig-class-object.svg)

*A class is the blueprint; objects are real instances created from it.*

```cpp
int main()
{
  MyRectangle r; // object creation
}
```

## Accessing Object Members

Before an object's members can be accessed from outside, they must be declared `public` in the `class` definition using the `public` keyword followed by a colon. Without this keyword, the members will have `private` access by default, making them inaccessible outside of the `class` definition.

![Class diagram showing public, private, and protected sections with an outside access arrow](images/fig-access-specifiers.svg)

*Only `public` members are reachable from outside the class.*

```cpp
class MyRectangle
{
public:
  int x, y;
  int getArea() { return x * y; }
};
```

The members of this object can now be reached using the dot operator (`.`) after the instance name.

```cpp
r.x = 10;
r.y = 5;
int z = r.getArea(); // 50 (5*10)
```

Any number of objects can be created based on a `class`, and each one of them will have its own set of fields and methods.

```cpp
MyRectangle r2; // another instance of MyRectangle
r2.x = 25; // not same as r.x
```

When using an object pointer, the arrow operator (`->`) allows access to the object’s members. This operator behaves like the dot operator, except that it dereferences the pointer first. It is used exclusively with pointers to objects.

```cpp
MyRectangle r;
MyRectangle *p = &r; // object pointer
r.x = 2;
r.y = 3;
p->getArea(); // 6 (2*3)
(*p).getArea(); // alternative syntax
```

## Forward Declaration

Classes, just like functions, must be declared before they can be referenced. If a `class` definition does not appear before the first reference to that `class`, a `class` prototype can be specified above the reference instead.

```cpp
class MyClass; // class prototype
```

This forward declaration allows the `class` to be referenced in contexts that do not require the `class` to be fully defined.

```cpp
class MyClass; // class prototype
// ...
MyClass* p; // allowed
MyClass f(MyClass&); // allowed
MyClass o; // error, definition required
sizeof(MyClass); // error, definition required
```

Even with a prototype, you still cannot create an object of a `class` before it has been defined.

## Constructors

![Figure showing a constructor turning arguments into an initialized object](images/fig-constructors.svg)

*A [constructor](glossary.md#constructor) runs when an object is created, giving its members a valid initial state.*

In addition to fields and methods, a `class` can contain a constructor. This is a special kind of method used to construct, or instantiate, the object. It always has the same name as the `class` and does not have a return type. To be accessible from another `class`, the constructor needs to be declared in a section marked with the `public` access modifier.

```cpp
class MyRectangle
{
public:
  int x, y;
  MyRectangle();
};

MyRectangle::MyRectangle() { x = 10; y = 5; }
```

When a new instance of this `class` is created, the constructor method will be called, which in this case assigns default values to the fields.

```cpp
int main()
{
  MyRectangle s;
}
```

## Constructor Overloading

As with any other function or method, the constructor can be overloaded. This will allow an object to be created with different argument lists.

```cpp
class MyRectangle
{
public:
  int x, y;
  MyRectangle();
  MyRectangle(int, int);
};

MyRectangle::MyRectangle() { x = 10; y = 5; }
MyRectangle::MyRectangle(int a, int b) { x = a; y = b; }
```

With the two constructors defined here, the object can be initialized either with no arguments or with two arguments used to assign the fields.

```cpp
// Calls parameterless constructor
MyRectangle r;

// Calls constructor accepting two integers
MyRectangle t(2, 3);
```

C++11 added the ability for constructors to call other constructors. Using this feature, called constructor delegation, the parameterless constructor created earlier is redefined here to call the second constructor.

```cpp
MyRectangle::MyRectangle() : MyRectangle(10, 5) {}
```

## This Keyword

Inside the constructor, as well as in any other methods belonging to the object—so-called instance methods—a special keyword called `this` can be used. This is a pointer to the current instance of the `class`. It can be useful if, for example, the constructor’s parameter names are the same as the field names. The fields can then still be accessed by using the `this` pointer, even though they are overshadowed by the parameters.

```cpp
MyRectangle::MyRectangle(int x, int y)
{
  this->x = x;
  this->y = y;
}
```

## Field Initialization

As an alternative to assigning fields inside the constructor, fields may also be assigned by using the constructor initializer list. This list starts with a colon after the constructor parameters, followed by calls to the field’s own constructors.

```cpp
MyRectangle::MyRectangle(int a, int b) : x(a), y(b) {}
```

Fields can also be assigned an initial value in their `class` definition, a convenient feature that was added in C++11. This is the recommended way of assigning default values to fields. The value is automatically assigned when a new instance is created, before the constructor is run. As such, this assignment can be used to specify a default value for a field that may be overridden in the constructor.

```cpp
class MyRectangle
{
public:
  int x = 10;
  int y = 5;
};
```

Recall that a reference must be set at the same time as it is declared. Therefore, a reference field cannot be set in the body of the constructor, but must be initialized either in the `class` definition or in the constructor initializer list.

```cpp
class Foo
{
public:
  int x;
  int& ref1 = x;
  int& ref2;
  Foo();
};
Foo::Foo() : ref2(x) {}
```

## Default Constructor

If no constructors are defined for a `class`, the compiler will automatically create a default parameterless constructor when the program compiles. Because of this, a `class` can be instantiated even if no constructor has been implemented. The default constructor will only allocate memory for the object. It will not initialize the fields. In contrast to global variables, fields in C++ are not automatically initialized to their default values. The fields will contain whatever garbage is left in their memory locations until they are explicitly assigned values.

## Destructor

In addition to constructors, a `class` can also have an explicitly defined [destructor](glossary.md#destructor). The destructor is used to release any resources allocated by the object. It is called automatically before an object is destroyed, either when the object passes out of scope or when it is explicitly deleted for objects created with the `new` operator. The name of the destructor is the same as the `class` name, but preceded by a tilde (`~`). A `class` may only have one destructor, and it never takes any arguments or returns anything.

```cpp
class Semaphore
{
  bool *sem;
public:
  Semaphore()  { sem = new bool; }
  ~Semaphore() { delete sem; }
};
```

## Special Member Functions

The default constructor and the destructor are both special member functions that the compiler will automatically provide for any `class` that does not explicitly define them. Four other special functions are the [move constructor](glossary.md#move-constructor--move-assignment), the move assignment operator, the [copy constructor](glossary.md#copy-constructor--copy-assignment), and the copy assignment operator. With the C++11 standard came ways of controlling whether to allow these special member functions through the `delete` and `default` specifiers. The `delete` specifier forbids the calling of a function, whereas the `default` specifier explicitly states that the compiler-generated default will be used.

```cpp
class A
{
public:
  // Explicitly include default constructor
  A() = default;

  // Explicitly include default destructor
  ~A() = default;

  // Disable move constructor
  A(A&&) noexcept = delete;

  // Disable move assignment operator
  A& operator=(A&&) noexcept = delete;

  // Disable copy constructor
  A(const A&) = delete;

  // Disable copy assignment operator
  A& operator=(const A&) = delete;
};
```

## Object Initialization

C++ provides a number of different ways to create objects and initialize their fields. The following `class` will be used to illustrate these methods.

```cpp
class MyClass
{
public:
  int i;
  MyClass() = default;
  MyClass(int x) : i(x) {}
};
```

## Direct Initialization

The object creation syntax that has been used so far is called direct initialization. This syntax can include a set of parentheses that are used to pass arguments to a constructor in the `class`. If the parameterless constructor is used, the parentheses are left off.

```cpp
// Direct initialization
MyClass a(5);
MyClass b;
```

## Value Initialization

An object can also be value-initialized. The object is then created by using the `class` name followed by a set of parentheses. The parentheses can supply constructor arguments or remain empty to construct the object using the parameterless constructor. A value initialization creates only a temporary object, which is destroyed at the end of the statement. To preserve the object, it must either be copied to another object or assigned to a reference. Assigning the temporary object to a reference will maintain the object until that reference goes out of scope.

```cpp
// Value initialization
const MyClass& a = MyClass();
MyClass&& b = MyClass(); // alternative
```

A value-initialized object is almost identical to one created by using default initialization. A minor difference is that non-`static` fields will in some cases be initialized to their default values when using value initialization.

## Copy Initialization

If an existing object is assigned to an object of the same type when it is declared, the new object will be copy initialized. This means that each member of the existing object will be copied to the new object.

```cpp
// Copy initialization
MyClass a = MyClass(); // copy temporary object to a
MyClass b = a; // copy object a to b
```

This works because of the implicit copy constructor that the compiler provides, which is called for these kinds of assignments. The copy constructor takes a single argument, usually a `const` reference of its own type, and then constructs a copy of the specified object. This behavior is different from many other languages, such as Java and C#. In those languages, initializing an object with another object will only copy the object’s reference and not create a new object copy. The copy constructor can be user defined, allowing the developer to decide how the object members should be copied.

## New Initialization

An object can be initialized through dynamic memory allocation by using the `new` keyword. Dynamically allocated memory must be used through a pointer or reference. The `new` operator returns a pointer, so to assign it to a reference, it needs to be dereferenced first. Remember that dynamically allocated memory must be explicitly freed once it is no longer needed.

```cpp
// New initialization
MyClass* a = new MyClass(); // object pointer
MyClass& b = *new MyClass(); // object reference
// ...
delete a;
delete &b;
```

## Aggregate Initialization

There is a syntactic shortcut available when initializing an object called aggregate initialization. This syntax allows fields to be set by using a curly bracket–enclosed list of initializers, in the same way as can be done with arrays. Aggregate initialization can only be used when the `class` type does not include any constructors, `virtual` functions, or base `classes`. The fields must also be `public`, unless they are declared as `static`. Each field will be set in the order they appear in the `class`.

```cpp
// Aggregate initialization
MyClass a = { 2 }; // i is 2
```

## Uniform Initialization

Uniform initialization was introduced in C++11 to provide a consistent way to initialize any type. This syntax looks the same as aggregate initialization, without the use of the equals sign.

```cpp
// Uniform initialization
MyClass a { 3 }; // i is 3
```

This initialization syntax works not just for `classes` but for any type, including primitives, strings, arrays, and standard library containers such as `vector`.

```cpp
#include <string>
#include <vector>
using namespace std;

int main()
{
  int i { 1 };
  string s { "Hello" };
  int a[] { 1, 2 };
  int *p = new int [2] { 1, 2 };
  vector<string> box { "one", "two" };
}
```

Uniform initialization can be used to call a constructor. This is done automatically by passing along the proper arguments for that constructor within the curly brackets.

```cpp
// Call parameterless constructor
MyClass b {};

// Call copy constructor
MyClass c { b };
```

A `class` can define an initializer-list constructor. This constructor is called during uniform initialization and takes priority over other forms of construction, provided that the type specified for the `initializer_list` `template` matches the type of the curly bracket–enclosed list of arguments. The argument list can be any length, but all elements must be of the same type. In the following example, the type of `initializer_list` is `int`, and so the integer list used to construct this object is passed to the constructor. These integers are then displayed using a range-based `for` loop.

```cpp
#include <iostream>
using namespace std;
class NewClass
{
public:
  NewClass(initializer_list<int>);
};
```

```cpp
NewClass::NewClass(initializer_list<int> args)
{
  for (auto x : args)
    cout << x << " ";
}

int main()
{
  NewClass a { 1, 2, 3 }; // "1 2 3"
}
```

## Designated Initializers

C++20 introduced designated initializers, which allow non-`static` fields to be initialized by name in a brace-enclosed initializer list. Fields left unspecified are initialized to their default values.

```cpp
class TestClass
{
public:
  int a = 1;
  int b = 2;
};

int main()
{
  TestClass o1 { .a = 3, .b = 4 }; // ok, a = 3, b = 4
  TestClass o2 { .a = 5 }; // ok, a = 5, b = 2
  TestClass o3 { .b = 6 }; // ok, a = 1, b = 6
}
```

Designated initializers can be used together with both uniform and aggregate initialization. All designated fields must appear in the order of their declaration in the `class`, and mixing designated and nondesignated initializers is not allowed.

```cpp
int main()
{
  TestClass o4 { .b = 0, .a = 1 }; // error, out of order
  TestClass o5 { .a = 5, 3 }; // error, designated and non-designated
}
```

## Example: A Simple Class

```cpp
#include <iostream>
#include <string>
using namespace std;

class Student {
public:
  string name;
  int year;

  void print() {
    cout << name << " (year " << year << ")\n";
  }
};

int main() {
  Student s;
  s.name = "Amina";
  s.year = 1;
  s.print();
}
```
## What You Learned

- Classes bundle data and methods.
- Constructors initialize objects; destructors clean up.
- [Encapsulation](glossary.md#encapsulation) (`public`/`private`) protects object state.

## Exercises

1. Create a `Car` class with `brand` and `year` fields and a `print()` method. *(Hint: use `public:`.)*
2. Add a constructor that sets both fields. *(Hint: `Car(string b, int y): brand(b), year(y) {}` )*
3. Make fields private and add a public method to display them. *(Hint: private data + public getter/print.)*
4. Add a destructor `~Car()` that prints a message when the object is destroyed. *(Hint: `~Car() { cout << "gone\n"; }`.)*
5. Create two `Car` objects and show that each keeps its own field values. *(Expected: changing one does not change the other.)*
