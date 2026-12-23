# Type Conversions and Smart Pointers

![Type Conversions and Smart Pointers banner showing a cast and an owning smart pointer](images/banner-12.svg)

*Conversions change how a value is viewed; smart pointers express ownership so memory is released automatically.*

This chapter covers converting between types and managing dynamic memory safely with smart pointers.

Converting an expression from one type to another is known as type conversion. This can be done implicitly or explicitly.

![Diagram showing a smart pointer owning a heap object](images/fig-smart-pointer.svg)

*Smart pointers model ownership and release memory automatically.*

## Implicit Conversions

An implicit conversion is performed automatically by the compiler when an expression needs to be converted to a compatible type. For example, any conversions between the primitive data types can be done implicitly.

```cpp
long a = 5; // int implicitly converted to long
double b = a; // long implicitly converted to double
```

These implicit primitive conversions can be further grouped into two kinds: promotion and demotion. Promotion occurs when an expression gets implicitly converted into a larger type, and demotion occurs when converting an expression to a smaller type. Because a demotion can result in the loss of precision, these conversions will generate a warning on most compilers. If the potential information loss is intentional, the warning can be suppressed by using an explicit cast.

```cpp
// Promotion
long a = 5; // int promoted to long
double b = a; // long promoted to double
// Demotion
int c = 10.5; // warning: possible loss of data
bool d = c; // warning: possible loss of data
```

## Explicit Conversions

The first explicit cast is the one inherited from C, commonly called the C-style cast. Place the desired data type in parentheses to the left of the expression that needs to be converted. Avoid this cast in modern C++ code.

```cpp
int c = (int)10.5; // double demoted to int
char d = (char)c; // int demoted to char
```

## C++ Casts

The C-style cast works for most primitive conversions, but for objects and pointers it is too permissive. For finer control, C++ introduced four named casts (new-style casts): `static_cast`, `reinterpret_cast`, `const_cast`, and `dynamic_cast`.

```cpp
static_cast<new_type> (expression)
reinterpret_cast<new_type> (expression)
const_cast<new_type> (expression)
dynamic_cast<new_type> (expression)
```

Each named cast takes the new type in angle brackets and the expression to convert in parentheses. This makes the intended conversion explicit, which helps the compiler catch mistakes. By contrast, the C-style cast combines the behavior of `static_cast`, `reinterpret_cast`, and `const_cast`, making subtle conversion errors easier to introduce.

![Four cards describing static_cast, reinterpret_cast, const_cast, and dynamic_cast](images/fig-cast-types.svg)

*Pick the cast that says what you mean.*

## Static Cast

The `static_cast` performs conversions between compatible types. It is similar to the C-style cast, but more restrictive. For example, the C-style cast would allow an integer pointer to point to a `char`.

```cpp
char c = 10; // 1 byte
int *p = (int*)&c; // 4 bytes
```

Since this results in a four-byte pointer pointing to one byte of allocated memory, writing to this pointer will either cause a [runtime error](glossary.md#runtime-error) or overwrite some adjacent memory.

```cpp
*p = 5; // runtime error: stack corruption
```

In contrast to the C-style cast, the `static_cast` will allow the compiler to check that the pointer and pointee data types are compatible, which allows the programmer to catch this incorrect pointer assignment during compilation.

```cpp
int *q = static_cast<int*>(&c); // compile-time error
```

## Reinterpret Cast

To force the pointer conversion in the same way as the C-style cast does in the background, the `reinterpret_cast` would be used instead.

```cpp
int *r = reinterpret_cast<int*>(&c); // forced conversion
```

This cast handles conversions between certain unrelated types, such as from one pointer type to another incompatible pointer type. It performs a binary copy of the data without altering the underlying bit pattern. The result of such a low-level operation is system-specific and therefore not portable. Use it with caution, and only when there is no safer alternative.

## Const Cast

The third C++ cast is the `const_cast`. This one is primarily used to add or remove the `const` modifier from a variable.

```cpp
const int myConst = 5;
int *nonConst = const_cast<int*>(&myConst); // removes const
```

Although the `const_cast` allows the value of a constant to be changed, doing so is still invalid code that may cause a runtime error. This could occur, for example, if the constant was located in a section of read-only memory.

```cpp
*nonConst = 10; // potential runtime error
```

The `const_cast` is instead used mainly when there is a function that takes a non-constant pointer argument, even though it does not modify the pointee.

```cpp
#include <iostream>

void print(int *p) { std::cout << *p; }
```

The function can then be passed a constant variable by using a `const_cast`.

```cpp
print(&myConst); // error: cannot convert const int* to int*
print(nonConst); // allowed
```

## C-Style and New-Style Casts

Remember that the C-style cast can also remove the `const` modifier, but since it does this conversion behind the scenes, the C++ casts are preferable. Another reason to use the C++ casts is that they are easier to find in the source code than the C-style casts. This is important because casting errors can be difficult to discover. A third reason for using the C++ casts is that they are unpleasant to write. Since explicit conversions can often be avoided, this was done intentionally so that programmers would look for a different solution.

## Dynamic Cast

The fourth and final C++ cast is the `dynamic_cast`. This cast is only used to convert object pointers and object references into other pointers or reference types in the inheritance hierarchy. It is the only cast that ensures the object pointed to can be converted, by performing a runtime check that the pointer refers to a complete object of the destination type. For this runtime check to be possible, the object must be polymorphic. That is, the `class` must define or inherit at least one `virtual` function. This is because the compiler will only generate the needed runtime type information for such objects. In the following code segment, a `MyChild` pointer is converted into a `MyBase` pointer using a `dynamic_cast`. This derived-to-base conversion succeeds, because the `MyChild` object includes a complete `MyBase` object.

```cpp
class MyBase { public: virtual void test() {} };
class MyChild : public MyBase {};

int main()
{
  MyChild *child = new MyChild();
  MyBase  *base = dynamic_cast<MyBase*>(child); // ok
  // ...
  delete child;
}
```

The next example attempts to convert a `MyBase` pointer into a `MyChild` pointer. Since the `MyBase` object does not contain a complete `MyChild` object, this pointer conversion will fail. To indicate this, the `dynamic_cast` returns a null pointer. This gives programmers a convenient way to check whether a conversion has succeeded during runtime.

```cpp
MyBase *base = new MyBase();
MyChild *child = dynamic_cast<MyChild*>(base);
if (child == nullptr) cout << "Null pointer returned";
delete base;
```

If a reference is converted instead of a pointer, the `dynamic_cast` will then fail by throwing a `bad_cast` [exception](glossary.md#exception). This needs to be handled using a `try-catch` statement.

```cpp
#include <exception>
#include <iostream>
using namespace std;

class MyBase { public: virtual void test() {} };
class MyChild : public MyBase {};

int main()
{
  MyBase *base = new MyBase();
  try {
    MyChild &child = dynamic_cast<MyChild&>(*base);
  }
  catch(const bad_cast &e) {
    cout << e.what(); // "std::bad_cast"
  }
  delete base;
}
```

## Dynamic or Static Cast

The advantage of using a `dynamic_cast` is that it allows the programmer to check whether a conversion has succeeded during runtime. The disadvantage is that there is a performance overhead associated with doing this check. For this reason, using a `static_cast` would have been preferable in the first example, because a derived-to-base conversion will never fail.

```cpp
MyBase *base = static_cast<MyBase*>(child); // ok
```

However, in the second example, the conversion may either succeed or fail. It will fail if the `MyBase` object contains a `MyBase` instance, and it will succeed if it contains a `MyChild` instance. In some situations, this may not be known until runtime. When this is the case, a `dynamic_cast` is a better choice than a `static_cast`.

```cpp
// Succeeds for a MyChild object
MyChild *child = dynamic_cast<MyChild*>(base);
```

If the base-to-derived conversion had been performed using a `static_cast` instead of a `dynamic_cast`, the conversion would not have failed. It would have returned a pointer that referred to an incomplete object. Dereferencing such a pointer can lead to runtime errors.

```cpp
// Allowed, but invalid
MyChild *child = static_cast<MyChild*>(base);
```

## Smart Pointers

![Figure comparing unique_ptr, shared_ptr, and weak_ptr ownership models](images/fig-smart-pointers.svg)

*`unique_ptr` has one owner, `shared_ptr` shares ownership with a reference count, and `weak_ptr` observes without owning.*

Several smart pointer `classes` were added in C++11 for managing dynamically allocated memory and resources in general. By using these container `classes` instead of raw pointers, it is no longer necessary to manually delete objects created with the `new` keyword. This simplifies coding by helping to prevent memory leaks.

Because ownership is tied to scope, a smart pointer also gives you [exception safety](glossary.md#exception-safety): if an exception unwinds the stack before the object is used, the memory is still released, so there is no cleanup path for you to forget.

## Unique Pointer

The first smart pointer covered here is the unique pointer ([`std::unique_ptr`](glossary.md#stdunique_ptr)), which acts as a container for a raw pointer. It replaces the deprecated `auto_ptr`, which was removed in C++17. The following example shows how to use a unique pointer.

```cpp
#include <memory> // include smart pointers
#include <iostream>
using namespace std;
struct Foo
{
  int val;
  Foo() { cout << "1"; }
  ~Foo() { cout << "3"; }
};
int main()
{
  unique_ptr<Foo> p(new Foo()); // "1"
  p->val = 2;
  cout << p->val; // "2"
} // "3"
```

The output of this code is `123` as the pointer is created, used, and then destroyed automatically when it goes out of scope. The smart pointer is created not through assignment but instead by passing a raw pointer to its constructor. Once created, however, the smart pointer is used like a regular pointer, in this case with the arrow operator (`->`) to dereference the pointer and access the member of the object in a single operation. As the name implies, a unique pointer has exclusive ownership of the object it points to and therefore cannot be copied. It can, however, transfer ownership to another unique pointer using the `std::move` function. After completing such a transfer, the original pointer will automatically be set to `nullptr`.

```cpp
unique_ptr<Foo> u1(new Foo());
unique_ptr<Foo> u2 = u1; // compile-time error
unique_ptr<Foo> u3 = move(u1); // transfers ownership
```

## Shared Pointer

In cases where shared ownership of a dynamically allocated object is necessary, there is the shared pointer ([`std::shared_ptr`](glossary.md#stdshared_ptr)). Unlike the unique pointer, a shared pointer can be copied. The memory for the object will not be deallocated until the last remaining shared pointer owning the object is destroyed, either by going out of scope or by resetting the pointer to `nullptr` manually.

```cpp
shared_ptr<Foo> s1(new Foo());
shared_ptr<Foo> s2 = s1; // extends ownership
s1 = nullptr; // reset pointer
s2 = nullptr; // reset last pointer and delete memory
```

As of C++14, the use of the `new` keyword is discouraged in most circumstances. Instead, the `std::make_unique` and `std::make_shared` functions are recommended when allocating dynamic memory.

```cpp
unique_ptr<Foo> u = make_unique<Foo>();
shared_ptr<int> s = make_shared<int>(10);
```

Both of these helper functions perform value initialization. Since C++20, there are also functions available for doing default initialization. This avoids unnecessary initialization in situations where the initial value is not needed. Type deduction is used here to avoid having to specify the type twice.

```cpp
auto u2 = make_unique_for_overwrite<Foo>();
auto s2 = make_shared_for_overwrite<int>();
```

## Weak Shared Pointer

A weak shared pointer ([`std::weak_ptr`](glossary.md#stdweak_ptr)) can be created from a shared pointer. Unlike a `shared_ptr`, it is non-owning: the object is cleaned up when the last `shared_ptr` goes out of scope, even if weak pointers still exist. To access the referenced object, convert the weak pointer to a `shared_ptr` with `lock()`. The following example illustrates this.

```cpp
#include <memory>
#include <iostream>
using namespace std;

void observe(weak_ptr<int> weak)
{
  shared_ptr<int> s = weak.lock();
  if (s != nullptr) {
    cout << "Pointer is " << *s << endl;
  }
  else {
    cout << "Pointer has expired" << endl;
  }
}

int main()
{
  shared_ptr<int> s = make_shared<int>(5);
  weak_ptr<int> w = s; // copy pointer without ownership
  observe(w); // "Pointer is 5"
  s = nullptr; // delete managed object
  observe(w); // "Pointer has expired"
}
```
## What You Learned

- C++ performs some conversions implicitly, but explicit casts can make intent clearer.
- `unique_ptr` gives exclusive ownership; `shared_ptr` shares ownership.
- Smart pointers help avoid memory leaks.

## Exercises

1. Convert a `double` to `int` and print both values. *(Example: `3.9` becomes `3`.)*
2. Create a `std::unique_ptr<int>` and print its value. *(Hint: `make_unique<int>(5)`.)*
3. Explain when you would use `shared_ptr` instead of `unique_ptr`. *(Hint: shared ownership.)*
4. Use `static_cast<double>` so that `5 / 2` evaluates as `2.5`. *(Expected: `2.5`, not `2`.)*
5. Try a `dynamic_cast` on a base class pointer and check the result for `nullptr`. *(Hint: a failed downcast returns `nullptr`.)*
