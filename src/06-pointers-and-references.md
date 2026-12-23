# Pointers and References

![Pointers and References banner showing a pointer pointing to a value in memory](images/banner-06.svg)

*A pointer stores an address; a reference gives another name to the same object.*

This chapter explains how C++ accesses memory and objects through pointers and references.

A pointer is a variable that contains the memory address of another variable, function, or object, called the pointee.

## Creating Pointers

Pointers are declared like any other variable, except that an asterisk (`*`) is placed between the data type and the pointer’s name. The data type determines what kind of memory the pointer can point to. More than one pointer can be declared in the same statement using the comma operator. In that case, the asterisk must be placed before each identifier, not after the type.

![Diagram showing a pointer storing the address of a variable](images/fig-pointer-memory.svg)

*A pointer stores an address; dereferencing (`*p`) accesses the value at that address.*

```cpp
int* p; // pointer to an integer
int *q; // alternative syntax
int *a, *b, *c; // multiple pointers
```

To make a pointer point at a variable, prefix the variable with the address-of operator (`&`) to take its address.

```cpp
int i = 10;
p = &i; // address of i assigned to p
```

## Dereferencing Pointers

The pointer now contains the memory address of the integer variable. Using the pointer in an expression yields this address. To obtain the actual value stored at that address, the pointer must be prefixed with an asterisk, known as the dereference operator (`*`).

```cpp
#include <iostream>
using namespace std;

int main()
{
  int i = 10;
  int* p = &i;
  cout << "Address of i: " << p << endl; // e.g. 0017FF1C
  cout << "Value of i: " << *p << endl; // 10
}
```

When writing to the pointer, the same method is used. Without the asterisk, the pointer is assigned a new memory address, and with the asterisk the actual value of the variable pointed to will be updated.

```cpp
p = &i;  // address of i assigned to p
*p = 20; // value of i changed through p
```

If a second pointer is created and assigned the value of the first pointer, it will then get a copy of the first pointer’s memory address.

```cpp
int* p2 = p; // copy of p (copies address stored in p)
```

## Pointing to a Pointer

Sometimes it can be useful to have a pointer that can point to another pointer. This is done by declaring a pointer with two asterisks and then assigning it the address of the pointer that it will reference. This way, when the address stored in the first pointer changes, the second pointer can follow that change.

```cpp
int** r = &p; // pointer to p (assigns address of p)
```

Reading the second pointer now gives the address of the first pointer. Dereferencing the second pointer gives the address of the variable, and dereferencing it again gives the value of the variable.

```cpp
cout << "Address of p: " << r << endl; // e.g. 0017FF28
cout << "Address of i: " << *r << endl; // e.g. 0017FF1C
cout << "Value of i: "   << **r << endl; // 20
```

## Dynamic Allocation

One of the main uses of pointers is to allocate memory during runtime—so-called dynamic allocation. In the examples so far, the programs have only had as much memory available as was declared for the variables at compile time. This is referred to as `static` allocation, and those variables are stored on the stack. If any additional memory is needed at runtime, the `new` operator has to be used. This operator allows for dynamic allocation of memory, which can only be accessed through pointers and is stored on the heap. The `new` operator takes either a primitive data type or an object type as its argument, and it will return a pointer to the allocated memory as long as there is sufficient memory available.

```cpp
int* d = new int; // dynamic allocation
```

An important thing to know about dynamic allocation is that the allocated memory will not be released like the rest of the program memory when it is no longer required. Instead, it has to be manually released with the `delete` keyword. This allows you to control the lifetime of a dynamically allocated object, but it also means that you are responsible for deleting it once it is no longer needed. Forgetting to delete memory allocated with the `new` keyword causes memory leaks, because that memory will stay allocated until the program shuts down.

```cpp
delete d; // release allocated memory
```

In modern C++, prefer smart pointers over raw owning pointers because they manage deallocation automatically. Smart pointers are covered in a later chapter.

## Null Pointer

A pointer should be set to null when it is not assigned to a valid address. Such a pointer is called a null pointer. Doing this will allow you to check whether the pointer can be safely dereferenced, because a valid pointer will never be null. Before C++11, the constant `NULL` or the integer zero was used to symbolize the null pointer. The `NULL` constant is defined in the `cstdio` standard library header, which is included through `iostream`.

```cpp
int* g = 0; // null pointer (unused pointer)
int* h = NULL; // null pointer
```

C++11 introduced the preferred keyword `nullptr` for null pointers, distinguishing them from the integer zero. The advantage of using `nullptr` is that unlike an integer zero, `nullptr` will not implicitly convert to an integer type. The literal has its own type, `std::nullptr_t`, which can only be implicitly converted to pointer and `bool` types.

```cpp
#include <iostream> // include nullptr_t type

int main()
{
  int* p = nullptr; // ok
  int i = nullptr; // error
  bool b = (bool) nullptr; // false
  std::nullptr_t mynull = nullptr; // ok
}
```

As seen earlier, a dynamically allocated object is accessed through a pointer and can be freed with `delete`. After deletion, the pointer still holds the old address, which is now invalid. Dereferencing it causes undefined behavior (often a runtime crash).

```cpp
int* m = new int; // allocate memory for object
delete m; // deallocate memory
*m = 5; // error: write access violation
```

To help prevent this, the deleted pointer should be set to null. Deleting a pointer that has already been deleted and set to null is safe. However, if the pointer has not been set to null, attempting to delete it again will cause memory corruption and possibly crash the program.

```cpp
delete m;
m = nullptr; // mark as null pointer
delete m; // safe
```

Since you may not always know whether a pointer is valid, a check should be made whenever a pointer is dereferenced to make sure that it is not null.

```cpp
if (m != nullptr) { *m = 5; } // check for valid pointer
if (m) { *m = 5; } // alternative
```

## References

![Figure showing a reference as another name for the same memory location](images/fig-references.svg)

*A reference (`int&`) binds to an existing object — it is an alias, not a copy.*

References allow programmers to create new names for a variable. They provide a simpler and safer alternative to pointers that should be used in favor of pointers whenever possible.

## Creating References

A reference is declared in the same way as a regular variable, except that an ampersand is appended between the data type and the variable name. Furthermore, a reference must be initialized when it is declared, with a variable of the specified type.

```cpp
int x = 5;
int& r = x; // r is an alias to x
int &s = x; // alternative syntax
int& t; // error: must be initialized
```

Once the reference has been assigned, or seated, it can never be reseated to another variable. The reference has in effect become an alias for the variable and can be used exactly as though it were the original variable.

```cpp
r = 10; // assigns value to r/x
```

## References and Pointers

A reference is similar to a pointer that always points to the same thing. However, while a pointer is a variable that points to another variable or object, a reference is only an alias and does not have an address of its own.

![Side-by-side comparison of references and pointers](images/fig-ref-vs-pointer.svg)

*Quick comparison: references are aliases; pointers store addresses.*

```cpp
int* ptr = &r; // ptr assigned address of x
```

**Guideline:** when a pointer does not need to be reassigned or be null, prefer a reference. A reference must refer to a valid object, so code is usually simpler and safer.

```cpp
int* ptr = nullptr; // null pointer
int& ref = *ptr;
ref = 10; // error: invalid memory access
```

## Rvalue Reference

With C++11 came a new kind of reference called an rvalue reference. This reference can bind and modify temporary objects (rvalues), such as literal values and function return values. An rvalue reference is formed by placing two ampersands after the type.

```cpp
int&& ref = 1 + 2; // rvalue reference
```

The rvalue reference extends the lifetime of the temporary object and allows it to be used like an ordinary variable.

```cpp
ref += 3;
cout << ref; // "6"
```

The benefit of rvalue references is that they allow unnecessary copying to be avoided when dealing with temporary objects. This offers greater performance, particularly when handling larger types, such as strings and objects.

## Example: Pointer vs. Reference

```cpp
#include <iostream>
using namespace std;

void addOneByPointer(int* p) { *p += 1; }
void addOneByReference(int& r) { r += 1; }

int main() {
  int value = 10;

  addOneByPointer(&value); // pass address
  addOneByReference(value); // pass variable directly

  cout << value; // "12"
}
```
## What You Learned

- Pointers store memory addresses; references alias existing variables.
- Use `&` to get an address and `*` to dereference a pointer.
- Prefer references when possible, and prefer smart pointers for ownership.

## Exercises

1. Create an `int` variable and a pointer to it, then print the value using the pointer. *(Hint: `int* p = &x; cout << *p;`.)*
2. Write a function that doubles a number using a reference. *(Expected: input `5` becomes `10`.)*
3. Explain (in a comment) the difference between a pointer and a reference. *(Hint: address/can be null vs alias.)*
4. Write a function that swaps two integers using pointers. *(Expected: `(10, 20)` becomes `(20, 10)`.)*
5. Allocate an array with `new`, fill it, then release it with `delete[]`. *(Hint: forgetting `delete[]` causes a [memory leak](glossary.md#memory-leak).)*
