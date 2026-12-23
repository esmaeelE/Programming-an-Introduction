# Glossary

*Terms are defined once, in plain language, with a pointer to where the book explains them in depth. Use your browser's find function, or mdBook's search, to jump to a term.*

### Abstract class

A class that has at least one pure virtual function (`= 0`). It cannot be instantiated on its own; it exists to define an interface that every derived class must implement. Covered in [Inheritance and Polymorphism](09-inheritance-and-polymorphism.md).

### ADL (Argument-Dependent Lookup)

Also called *Koenig lookup*: when you call an unqualified function, the compiler
additionally searches the namespaces of the argument types. It is the reason
`cout << x` works without you writing `std::cout`. See
[Namespaces and Constants](11-namespaces-and-constants.md).

### Aggregate

A plain `struct` or `array` that can be initialized directly with a brace-enclosed
list — `Book b{"C++", 200};` — without any constructor being called. See
[Enums, Structs, and Unions](07-enums-structs-and-unions.md).

### Alias (type alias)

An alternative name for a type, written `using Size = std::size_t;`. The `using`
form has replaced the older `typedef` because it reads left to right.

### Array

A fixed-size sequence of elements of the same type, stored in one contiguous block of memory. The size must be known at compile time when it is a plain C-style array; `std::vector` is the flexible alternative. See [Arrays and Strings](05-arrays-and-strings.md).

### Class

A user-defined type that bundles data (its *members*) with the functions that operate on it (its *methods*). Declared with the `class` keyword. See [Classes and Constructors](08-classes-and-constructors.md).

### Compilation

Translating source code into machine code. In C++ this happens in four stages — preprocessor, compiler, assembler, and linker — and it is what makes errors visible before the program is ever executed. See [What Happens When You Compile a C++ Program](introduction.md).

### Compile error

An error detected while translating source code, before the program runs at all. Typical causes are invalid syntax, a typo in a name, or a type mismatch. Compare with *runtime error*.

### Concept

A named, compile-time constraint on a template parameter, introduced in C++20.
Declaring `concept Integral = ...;` lets the compiler reject unsuitable types
with a readable message instead of a template traceback. See
[Templates and Headers](14-templates-and-headers.md).

### Const-correctness

The practice of marking everything that should not change as `const`, so the
compiler enforces your intent and readers can see it immediately.

### consteval

Declares an *immediate function* whose result must be produced at compile time.
Calling it where a constant expression is required is an error, not a warning.

### constexpr

States that an expression or function *may* be evaluated at compile time. In a
context that requires a constant, it *must* be. See
[What Makes C++ Fast](introduction.md).

### constinit

Guarantees that a variable with static or thread storage duration is initialized
at compile time. Unlike `const`, it does **not** make the variable read-only.

### Constructor

A special member function that runs automatically when an object is created. Its job is to give the object a valid starting state. Constructors have the same name as the class and no return type. See [Classes and Constructors](08-classes-and-constructors.md).

### Container

A standard-library type that holds a collection of objects — `std::vector`, `std::string`, `std::map` and friends. Containers manage their own memory and expose *iterators* for traversal.

### Copy constructor / copy assignment

The special member functions that define what happens when an object is copied:
`T(const T&)` and `T& operator=(const T&)`. The compiler generates defaults if
you do not write them.

### Coroutine

A function that can suspend itself and resume later, using `co_await`, `co_yield`,
and `co_return`. It enables asynchronous and lazy-evaluation patterns without
callback pyramids. Toolchain support is still settling; see the appendix.

### Declaration

A statement that introduces a name and its type without providing the implementation: `int area(int, int);`. A declaration tells the compiler the name exists; it does not supply the code.

### Definition

A statement that supplies the actual implementation or storage for a name: `int area(int w, int h) { return w * h; }`. Every definition is also a declaration, but not every declaration is a definition.

### Destructor

A special member function that runs automatically when an object is destroyed, normally to release whatever the constructor acquired. Written with a tilde: `~Car()`. See [Classes and Constructors](08-classes-and-constructors.md).

### Encapsulation

Grouping data together with the functions that use it, and hiding the data behind `private` so it can only be changed in controlled ways. One of the three pillars of object-oriented design.

### Enum (enumeration)

A user-defined type whose values are named constants. Prefer `enum class` over a plain `enum`, because it keeps the values inside the enum's own scope. See [Enums, Structs, and Unions](07-enums-structs-and-unions.md).

### Exception

An object used to signal that something went wrong. Thrown with `throw`, propagated up the call stack, and handled by a matching `try`/`catch`. See [Preprocessor and Exceptions](15-preprocessor-and-exceptions.md).

### Exception safety

The guarantee a function provides about the state of the program when an
exception escapes it. At minimum: no leaked resources and no half-constructed
objects. RAII is what makes these guarantees practical.

### Function

A named block of code that takes inputs (parameters) and optionally returns a value. Functions are how programs are broken into pieces that can be written, tested, and reused separately. See [Functions](04-functions.md).

### Generic programming

Writing code that works for *any* type satisfying a stated requirement, rather than for one specific type. In C++ this is done mainly with templates and, since C++20, concepts. See [Templates and Headers](14-templates-and-headers.md).

### Header file

A file (commonly `.h` or `.hpp`) holding declarations that many source files can `#include`. Headers declare; `.cpp` files define. Getting that division wrong is the usual cause of `multiple definition` errors.

### Header guard / `#pragma once`

Mechanisms that stop a header's contents being included twice, which would
otherwise produce `redefinition` errors. Include guards use `#ifndef`; most
compilers also support `#pragma once`. See
[Templates and Headers](14-templates-and-headers.md).

### Heap

The region of memory used for dynamic allocation. Objects created there live until they are explicitly released — which is why modern C++ prefers smart pointers that release them automatically. Compare with *stack*. See [Pointers and References](06-pointers-and-references.md).

### Inheritance

A mechanism where a new class (the *derived* class) reuses and extends the members of an existing class (the *base* class). Written `class Dog : public Animal`. See [Inheritance and Polymorphism](09-inheritance-and-polymorphism.md).

### Instance

One concrete object of a class. Each instance gets its own copy of the non-static members, so two objects of the same class never share ordinary field values.

### Iterator

An object that points to an element of a sequence — or one past its end — allowing algorithms to walk through any container without knowing what the container is.

### Lambda

An unnamed function written inline at the point of use, introduced with square brackets: `[](int x){ return x * 2; }`. Ideal for short functions passed to algorithms.

### Linkage

Whether a name is visible outside the file it is written in. A file-scope variable marked `static` has *internal* linkage (private to that file); one without `static` has *external* linkage (visible to the whole program). See [Static](10-static.md).

### Linker

The tool that combines the object files produced by the compiler, together with any libraries, into a single executable. Link errors therefore mean "the pieces did not fit together", not "the syntax was wrong".

### Lvalue

An expression that refers to an object which outlives the expression — something you can take the address of. In `x = 5`, the `x` is an lvalue; the `5` is not.

### Memory leak

Memory allocated on the heap and then lost track of, so it can never be reclaimed while the program runs. In C++ the usual cause is a `new` without a matching `delete`. See [Type Conversions and Smart Pointers](12-type-conversions-and-smart-pointers.md).

### Method

A member function of a class — a function that belongs to a type and operates on its objects.

### Module

A C++20 feature that packages declarations for other files to `import`, replacing much of the textual copying that `#include` performs. Toolchain support is still settling; see [Templates and Headers](14-templates-and-headers.md).

### Move constructor / move assignment

The special member functions that take ownership from a temporary:
`T(T&&)` and `T& operator=(T&&)`. They leave the source valid but empty, so no
deep copy is needed.

### Move semantics

Transferring a resource from one object to another instead of copying it, leaving
the source usable but empty. The reason `return v;` from a large local `vector`
costs almost nothing. Enabled by rvalue references.

### Namespace

A named scope that groups related declarations so they cannot collide with same-named code elsewhere. `std` is the one you will use most. See [Namespaces and Constants](11-namespaces-and-constants.md).

### Object

A region of memory that has a type. For a class type, an object is an *instance* of that class, with its own member values.

### Object file

The intermediate file produced by compiling one translation unit — `main.o` on Linux, `main.obj` on Windows. It is not yet runnable; the linker must still join it to the others.

### One Definition Rule (ODR)

Every entity in a program — class, function, variable — may be *defined* exactly once across the whole program. Breaking it produces a `multiple definition` linker error, which is why plain definitions must not be placed in headers. See [Templates and Headers](14-templates-and-headers.md).

### Operator overloading

Giving an existing operator a new meaning for your own types — making `+` add two points, or `<<` print one. The operator keeps its familiar shape while doing a type-specific job. See [Operator Overloading and Conversions](13-operator-overloading-and-conversions.md).

### Overload

Two or more functions — or operators — sharing a name but differing in parameter
types or count. The compiler selects the one whose parameters match the call.

### Override

The keyword applied when a derived class redefines a base class's `virtual`
function. It lets the compiler confirm you are actually overriding something and
not accidentally hiding it. See
[Inheritance and Polymorphism](09-inheritance-and-polymorphism.md).

### Pointer

A variable that holds the *address* of another object. Read `int* p` as "p is a pointer to int", and dereference it with `*` to reach the pointed-to value. See [Pointers and References](06-pointers-and-references.md).

### Polymorphism

Calling a derived class's overridden function through a base class pointer or reference, so the correct version is chosen at run time. Requires `virtual`. See [Inheritance and Polymorphism](09-inheritance-and-polymorphism.md).

### Preprocessor

The stage that runs *before* compilation, handling `#include`, `#define`, and `#ifdef`. It is purely textual: it pastes and substitutes, but understands nothing about C++ types. See [Preprocessor and Exceptions](15-preprocessor-and-exceptions.md).

### RAII

**R**esource **A**cquisition **I**s **I**nitialisation: acquire a resource when an object is constructed and release it when the object is destroyed, so cleanup happens automatically at scope exit. This is the single most important design idea in modern C++. See [The C++ Type System and Memory Model](introduction.md).

### Reference

An *alias* for an existing object. A reference must be initialized when created, can never be reseated to refer to something else, and is never null — which makes it safer than a pointer when you simply need another name for a value. See [Pointers and References](06-pointers-and-references.md).

### requires

The C++20 clause used to state constraints on template parameters, either after
the template head or as part of a `concept`. See
[Templates and Headers](14-templates-and-headers.md).

### Runtime error

An error that occurs while the program is running — dividing by zero, reading past the end of an array, dereferencing a null pointer. The compiler cannot catch these, which is why careful design matters.

### Rvalue

A temporary value that does not persist beyond the expression that produces it, such as the result of `a + b`. C++11's move semantics are built on distinguishing rvalues from lvalues.

### Rvalue reference

A reference written `T&&` that can bind to a temporary. It is the mechanism that
makes move semantics possible; ordinary references cannot bind to temporaries.

### SFINAE

**S**ubstitution **F**ailure **I**s **N**ot **A**n **E**rror: if substituting a
template argument fails, that overload is quietly discarded rather than being a
compilation error. C++20 concepts largely replace it.

### Smart pointer

An object from `<memory>` that owns dynamically allocated memory and releases it
automatically when the pointer goes out of scope. See
[Type Conversions and Smart Pointers](12-type-conversions-and-smart-pointers.md).

### Stack

The region of memory where automatic variables live. Allocation is a simple pointer move, making it the fastest option, and everything on it is freed automatically when its scope ends. Compare with *heap*. See [The C++ Type System and Memory Model](introduction.md).

### Static

Something that exists once for the whole program rather than once per object. `static` members are shared by every instance, `static` locals keep their value between function calls, and `static` globals are private to their file. See [Static](10-static.md).

### std::shared_ptr

A smart pointer with shared, reference-counted ownership. The object is destroyed
when the last `shared_ptr` pointing at it goes away.

### std::unique_ptr

A smart pointer with *exclusive* ownership. It cannot be copied, only moved, and
it is the default choice for a heap-allocated object.

### std::weak_ptr

A non-owning observer of an object owned by a `shared_ptr`. It can be promoted to
a `shared_ptr` to discover whether the object is still alive.

### Struct

Identical to a `class` except that its members are `public` by default. Use `struct` for plain data bundles and `class` when you need encapsulation. See [Enums, Structs, and Unions](07-enums-structs-and-unions.md).

### Template

A blueprint from which the compiler generates code for whichever type you supply: `template<typename T>`. One definition, many types — the core of generic programming in C++. See [Templates and Headers](14-templates-and-headers.md).

### Template instantiation

The concrete function or class the compiler generates from a template for a
particular type. `vector<int>` and `vector<string>` are two distinct
instantiations.

### Template specialization

A custom implementation of a template written for one specific type, which
overrides the generic version for that type only.

### Translation unit

A `.cpp` file combined with everything it `#include`s — the unit the compiler processes independently of the rest of the program. Compiling in translation units is what lets a large project rebuild in seconds. See [What Happens When You Compile a C++ Program](introduction.md).

### Type safety

The guarantee that an operation is only applied to a compatible type. C++ checks types at compile time, so an entire category of mistakes never survives to run time.

### Undefined behavior (UB)

Behavior the C++ standard does not define, such as reading past the end of an
array. Because the compiler may assume UB never happens, its effects can be
subtle and distant from the actual mistake.

### Value semantics

The default in C++: assigning or passing an object *copies* it rather than sharing it. Combined with small objects living on the stack, this is why simple C++ code is fast — there is no hidden bookkeeping.

### Variable

A named storage location with a type. The compiler uses the type to decide how much memory to reserve and which operations are legal.

### Virtual function

A member function declared `virtual` that is selected according to the *actual* type of the object at run time, rather than the type of the pointer or reference used to call it. See [Inheritance and Polymorphism](09-inheritance-and-polymorphism.md).

### vtable

The hidden dispatch table a compiler builds for a class that has virtual functions. One exists per such class, and it is what makes a `virtual` call reach the right overridden version.
