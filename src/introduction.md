# Introduction

![Introduction banner with a C++20 code snippet and a modern-features badge](images/banner-intro.svg)

*A beginner-friendly introduction to C++20, written for CS students learning to program.*

C++ is a general-purpose programming language created by Bjarne Stroustrup. First written in 1979 at Bell Labs as *C with Classes* and renamed C++ in 1983, it has since become an ISO standard (currently C++20, with C++23 published in 2023) used wherever performance, hardware control, or large-scale engineering matter.

What separates C++ from most newer languages is that it sits close to the machine without forcing you to stay there. You can manage memory byte by byte, or you can express ideas with classes, templates, containers, and algorithms — and in the second case the compiler will usually generate code that no hand-written assembly would beat. That combination of control and abstraction is the reason C++ has survived, and stayed relevant, for over four decades.

C++ is also a *multi-paradigm* language: the same language supports procedural code, object-oriented design, [generic programming](glossary.md#generic-programming) with templates, and functional-style constructs such as lambdas and algorithms. You do not have to learn all of them at once, but by the end of this book you will recognize all four and know when each is the right tool.

This book assumes you have never written a program. It builds from the ground up — terminals and compilers first, then the language itself, then object-oriented and generic programming — using Linux and VS Code as the working environment.

## What You Will Be Able to Do

By the end of this book you should be able to:

- Write, compile, and debug C++20 programs from the command line with `g++ -std=c++20`.
- Reason about **how a program uses memory**: the stack, the heap, pointers, references, and object lifetimes.
- Design programs with classes, inheritance, and polymorphism — and know when *not* to use inheritance.
- Write generic code with templates and constrain it with C++20 concepts.
- Handle errors properly with exceptions, and prevent them with RAII and smart pointers.
- Read a compiler error, find the real mistake, and fix it — the single most valuable skill in this list.
- Take a problem, design an algorithm, implement it, and test it.

If you can do all seven, you have crossed the hardest threshold in programming: going from *reading* code to *writing* it.

## Why Learn C++

- **Strong fundamentals:** C++ teaches concepts that transfer directly to almost every other language — variables, control flow, functions, data structures, and object-oriented design. Learn them here and you will recognize them everywhere.
- **Performance and control:** C++ gives you no garbage collector, no virtual machine, and no hidden runtime. You decide when memory is allocated and when it is released, which is why it remains the default choice for performance-critical software.
- **Real-world use:** C++ powers operating systems, game engines, databases, browsers, compilers, embedded systems, and financial trading systems. Learning it means learning how the software you use every day is actually built.
- **Multiple styles:** C++ supports procedural, object-oriented, and generic programming in one language, so you can choose the abstraction that fits the problem instead of being limited to one.
- **It makes other languages easier:** after C++, languages with automatic memory management feel like a deliberate simplification rather than a mystery — because you will know exactly what they are doing for you.

## How C++ Compares to Other Languages

No language is best at everything. The useful question is not "which language is best?" but "which trade-off does this language make?"

| | **C++** | **Python** | **Java** | **Rust** |
|---|---|---|---|---|
| Type checking | Static (at compile time) | Dynamic (at run time) | Static | Static |
| How it runs | Compiled to native machine code | Interpreted / bytecode on a VM | Bytecode on the JVM | Compiled to native machine code |
| Memory | You manage it (RAII, smart pointers) | Garbage collector | Garbage collector | Compiler-enforced ownership |
| Typical speed | Very fast | Slow | Fast | Very fast |
| Best for | Systems, games, engines, libraries | Scripting, data, automation | Enterprise, Android apps | Systems where safety is critical |
| Learning curve | Steep | Gentle | Moderate | Steep |

Two things stand out in that table. First, C++ and Rust are the only two here that compile straight to machine code with no runtime in between — that is where the speed comes from. Second, C++ is the only one where *you* are responsible for memory, which is simultaneously its greatest power and its greatest source of bugs. Chapters 6 and 12 of this book exist precisely to teach you to handle that responsibility well.

## What Happens When You Compile a C++ Program

C++ is a **compiled** language: you write source code, a compiler translates it into machine code, and then you run the result. Nothing interprets your program while it runs — by the time you execute it, every instruction is already in the form the CPU understands. That is the single biggest reason C++ is fast.

The translation happens in four distinct stages:

1. **Preprocessor.** Directives such as `#include`, `#define`, and `#ifdef` are handled textually before the real compiler sees your code. `#include <iostream>` simply pastes the contents of that header into your file.
2. **Compiler.** Your code is parsed, checked for errors, and translated into **assembly** — human-readable CPU instructions such as `mov`, `add`, and `jmp`. This is where most error messages come from, and where optimization happens.
3. **Assembler.** The assembly is converted into an **[object file](glossary.md#object-file)** (`main.o` on Linux, `main.obj` on Windows). An object file is not yet runnable: it may still refer to functions defined elsewhere.
4. **[Linker](glossary.md#linker).** All object files and any libraries you use are combined into a single executable. If you called `std::cout`, the linker is what connects your call to the actual implementation in the C++ standard library.

![Flow chart showing C++ build pipeline from source to executable](images/fig-compile-link-run.svg)

*The full pipeline: source → preprocessor → compiler → assembler → linker → executable.*

This is why a single `g++ main.cpp -o app` command actually hides four separate jobs, and why errors arrive in two flavours: **compile errors** (your code is invalid) and **link errors** (your code is valid, but something it refers to is missing or defined twice).

### Translation Units and Separate Compilation

Each `.cpp` file you compile is called a **[translation unit](glossary.md#translation-unit)**. A large program is never compiled as one enormous file — instead every `.cpp` is compiled independently into its own object file, and only the linker combines them.

That design has a practical consequence you will rely on constantly: **change one file, recompile only that file, and relink.** In a program with a thousand source files, editing one [function](glossary.md#function) takes seconds rather than minutes.

It also gives rise to the **[One Definition Rule (ODR)](glossary.md#one-definition-rule-odr)**: every entity — [class](glossary.md#class), function, [variable](glossary.md#variable) — may be defined only once across the whole program. Break that rule and you get a `multiple definition` linker error, which is exactly what Chapter 14 warns about when it tells you not to put plain definitions in a [header file](glossary.md#header-file).

### Compiled vs. Interpreted

Languages such as Python are commonly run through an interpreter or a virtual machine instead. Both approaches are useful: interpretation makes for fast iteration and portable scripts, while compilation gives you speed and early error detection.

For learning, C++ has an additional benefit — because errors surface *before* the program ever runs, the compiler becomes a strict but tireless teacher that catches mistakes you would otherwise spend hours hunting down at run time.

## A Short History: From C to C++

C++ grew out of the C programming language.

- **C** was developed in the early 1970s by Dennis Ritchie at **Bell Labs** (AT&T), and it became closely associated with **Unix**. C was powerful and efficient, which made it ideal for operating systems and system software.
- In 1979, **Bjarne Stroustrup** (also at Bell Labs) began creating “C with Classes” to add better tools for organizing large programs while keeping C's performance.
- In 1983, “C with Classes” was renamed **C++**. The `++` comes from C's increment operator, suggesting “the next step after C.”
- C++ kept compatibility with much of C, but added features such as classes, stronger type checking, templates, and modern standard library facilities.

## Computer History in the 20th Century

Understanding computer history helps explain why C and C++ exist, why Unix/Linux matter, and why low-level concepts still appear in modern programming.

![Timeline from punch cards and Unix to C, C++, Linux, and C++20](images/fig-history-timeline.svg)

*A short timeline showing the path from early machines to modern C++ development.*

![20th-century computer history timeline showing punch cards, vacuum tubes, transistors, Unix, microprocessors, PCs, and Linux](images/fig-20th-century-computer-history.svg)

*The 20th century moved computers from room-sized machines to personal and networked systems.*

### 1. Early 1900s: Punch Cards and IBM

Before modern keyboards/screens were common, data and programs were often represented with **punch cards** (holes in cards encoded information).

- **IBM** (International Business Machines) became a major company in punched-card tabulating and business machines.
- Computing work was often **batch processing**: prepare cards, run the job, wait for printed output.
- A small mistake could mean punching cards again and rerunning the whole job.
- This era shaped ideas like input/output, data processing, and automated calculation.

![Flow chart showing punch-card batch workflow](images/fig-punchcard-batch-flow.svg)

*Early programming often meant preparing input, running a batch job, and reading printed output.*

### 2. 1940s: Wartime Computing and Vacuum Tubes

In the 1940s, computers became electronic.

- Many early machines used **vacuum tubes** (fast for the time, but large, hot, and unreliable).
- Computers were huge and expensive, often used by governments, universities, and research labs.
- Programming was very low level and closely tied to the hardware.
- Famous examples from this era include machines like **ENIAC** (US) and other early electronic computers; they showed that electronic computation could solve real problems much faster than manual methods.

### 3. 1950s: Transistors, Mainframes, and Early Languages

The invention and adoption of the **transistor** made computers smaller, faster, and more reliable than vacuum-tube machines.

- **Mainframes** became common in large organizations.
- IBM was a major force in this period (for example, large business/scientific systems).
- Magnetic storage and better I/O made computers more practical for organizations.
- Early high-level languages appeared to reduce manual low-level coding:
  - **FORTRAN** (scientific/engineering)
  - **COBOL** (business)
  - **LISP** (symbolic/AI)

### 4. 1960s: Integrated Circuits, Minicomputers, Unix

**Integrated circuits (ICs)** put many electronic components on a chip, improving speed and reducing size/cost.

- **Minicomputers** (smaller than mainframes) spread computing to more labs and companies.
- At **Bell Labs**, Ken Thompson and Dennis Ritchie began building **Unix**.
- Early Unix work ran on a **DEC PDP-7** (a minicomputer).
- Terminals and time-sharing systems made interactive programming more common.
- This period strongly influenced the tools programmers still use today (shells, terminals, C/Unix style).

### 5. 1970s: Microprocessors, C, PDP-11, and VAX

The 1970s brought the **microprocessor** (a CPU on a chip), which made personal computers possible.

- **C** was developed at Bell Labs and Unix was rewritten in C, making Unix easier to port.
- Unix spread to systems such as the **PDP-11** and later **VAX** (DEC machines).
- The ARPANET/early networking ideas grew, leading toward the modern Internet.
- Programming languages and operating systems started to look more like the modern world.

### 6. 1980s: Personal Computers and C++

The 1980s made computing personal.

- Personal computers entered homes, schools, and offices.
- IBM PCs and compatible systems helped standardize a large part of the PC market.
- Graphical interfaces, mice, and commercial software made computers accessible to more people.
- **Bjarne Stroustrup** developed C++ (from C with Classes), adding better tools for large software while keeping performance.

### 7. 1990s: Linux, Internet, and Modern Software

In the 1990s, networked computing grew rapidly.

- **Linux** (1991, Linus Torvalds) became a major Unix-like kernel.
- The Internet and web expanded software development worldwide.
- Open-source development and GNU/Linux toolchains made learning and building software more accessible.
- C and C++ remained important for operating systems, performance-critical software, and infrastructure.

## Technology Evolution (Flow Chart)

![Flow chart showing evolution from punch cards to modern software](images/fig-computer-generations-flow.svg)

*Each generation built on the previous one: better hardware enabled better languages and bigger software systems.*

![Flow chart showing computer use moving from mainframes to minicomputers to PCs to internet to everywhere](images/fig-computer-use-flow.svg)

*Computers became smaller, cheaper, and available to more people over time.*

## Key 20th-Century Milestones

| Period | Hardware / Systems | Software / Languages | Why it mattered |
|---|---|---|---|
| 1900s–1930s | Punch cards, tabulating machines (IBM) | Early data processing workflows | Automated business/government calculations |
| 1940s | Vacuum tubes, early electronic computers | Machine code, assembly | Proved electronic programmable computing |
| 1950s | Transistors, mainframes | FORTRAN, COBOL, LISP | More reliable machines + higher-level programming |
| 1960s | Integrated circuits, minicomputers (PDP-7) | Unix, BASIC, early systems tools | Interactive computing became more accessible |
| 1970s | Microprocessors, PDP-11, VAX | C, Unix portability | Foundation for modern OS/toolchains |
| 1980s | Personal computers, IBM PC era | C++, MS-DOS/GUI ecosystems | Computing reached homes/schools/offices |
| 1990s | PCs + networks, servers | Linux, web technologies | Global connectivity and open-source growth |

## Computer Generations

| Generation | Approx. era | Main technology | Example effect |
|---|---|---|---|
| 1st | 1940s–1950s | Vacuum tubes | Very large, hot, expensive |
| 2nd | 1950s–1960s | Transistors | Smaller and more reliable |
| 3rd | 1960s–1970s | Integrated circuits | Minicomputers, wider use |
| 4th | 1970s–present | Microprocessors | PCs, laptops, phones |
| 5th (broad term) | later 20th/21st | Parallelism, networks, AI-era systems | Connected, intelligent systems |

## Ideas That Shaped Modern Computing

### Stored Programs

A key idea in modern computing is the **stored-program** concept: program instructions are stored in memory, not rewired by hand for every task. This made computers more flexible and easier to program.

### Operating Systems

As computers became more powerful, people needed software to manage hardware, files, and programs. This led to **operating systems**.

- **Unix** (Bell Labs) influenced many later systems.
- **Linux** carried the Unix-like tradition into open-source development.

### Compilers and Portability

A **compiler** translates human-readable source code into machine code. Compilers made high-level languages practical, and they are the reason a language can be both expressive and fast.

This is why C was so important: Unix could be rewritten in C and moved to different machines instead of being rewritten in assembly for each one. C++ inherited that portability — the same source code, recompiled, can target Linux, Windows, macOS, phones, and embedded devices.

## Low-Level and High-Level Languages

- **Low-level languages** are close to the hardware. Machine code and assembly language give fine control over memory and CPU instructions, but they are harder to write and port.
- **High-level languages** are closer to human thinking. They let programmers express algorithms more clearly, and compilers translate them into machine code.

C is often called a “middle-level” language because it combines low-level control (memory, pointers, hardware access) with high-level structure (functions, types, readable syntax).

## The Evolution of Programming Languages

Programming languages evolved step by step, from hardware-specific instructions to human-readable code.

![Flow chart showing programming language evolution from machine code to modern languages](images/fig-language-evolution-flow.svg)

*Languages moved from hardware-specific instructions toward more readable and portable abstractions.*

- **Ada Lovelace (1840s):** wrote a famous algorithm for Charles Babbage's Analytical Engine. It is often cited as an early example of programming thinking (even though the machine was not fully built).
- **Machine code (1940s):** programs were written as raw numeric instructions for a specific CPU.
- **Assembly language:** used symbolic names (mnemonics) instead of raw numbers, making low-level programming easier.
- **Plankalkül (1940s, Konrad Zuse):** an early high-level language design; influential historically, though not widely used at the time.
- **FORTRAN (1957, IBM):** one of the first widely used high-level languages, designed for scientific and engineering calculations.
- **LISP (1958, John McCarthy):** early language for symbolic processing and AI research.
- **COBOL (1959):** designed for business data processing.
- **ALGOL (late 1950s/60s):** influential in language design; many later languages borrowed its ideas.
- **BASIC (1964):** created to make programming more accessible to beginners/students.
- **C (early 1970s, Bell Labs):** portable systems language used to build Unix.
- **C++ (1980s+):** extended C with classes and other abstractions for large programs.

## Unix, Bell Labs, and Early Machines

- At **Bell Labs**, Ken Thompson and Dennis Ritchie created **Unix** in the late 1960s/early 1970s. Early Unix work ran on a **DEC PDP-7**.
- Unix was later rewritten in C, which made it easier to port to other machines.
- Unix and C spread across many systems, including machines like the **PDP-11** and **VAX** (also from DEC), and influenced operating systems, tools, and programming culture.

## Linux and the Unix Tradition

**Linux** was created in 1991 by Linus Torvalds as a Unix-like operating system kernel. Combined with GNU tools and other open-source software, it became the basis of modern Linux distributions used today for development, servers, and embedded systems.

This is one reason C/C++ development feels natural on Linux: the language, compiler toolchain, and operating-system tradition grew up together.

## C and C++ Compared

| Topic | C | C++ |
|---|---|---|
| Era | Early 1970s | 1980s onward |
| Main style | Procedural | Procedural + OOP + generic |
| Abstraction | Functions/structs | Classes, templates, RAII, etc. |
| Performance | High | High |
| Compatibility | Influenced C++ | Can use much C-style code |
| Typical use | OS, embedded, systems | Systems, games, engines, apps, libraries |

## C++ Standards: What Changed and When

C++ is standardized by **WG21**, the ISO C++ committee — a volunteer body of implementers, library designers, and language experts that meets several times a year. Because it moves deliberately (and by consensus), C++ changes slowly but in a well-considered direction.

| Standard | Year | What it introduced |
|---|---|---|
| **C++98** | 1998 | The first ISO standard. STL: containers, iterators, algorithms. Namespaces, exceptions, RTTI. |
| **C++03** | 2003 | Bug-fix release; no significant new features. |
| **C++11** | 2011 | The "modern C++" watershed. [Move semantics](glossary.md#move-semantics), [rvalue](glossary.md#rvalue) references, `auto`, range-`for`, lambdas, `nullptr`, `unique_ptr`/`shared_ptr`, `constexpr`, `enum class`, threads, uniform initialization, [`override`](glossary.md#override)/`final`. |
| **C++14** | 2014 | Generic lambdas, return-type deduction, `std::make_unique`, relaxed `constexpr`. A refinement release. |
| **C++17** | 2017 | Structured bindings, `if constexpr`, `std::optional`, `std::variant`, `std::string_view`, `std::filesystem`, inline variables, class [template](glossary.md#template) argument deduction. |
| **C++20** | 2020 | **Concepts**, **ranges**, **coroutines**, **modules**, three-way comparison `<=>`, `std::format`, `std::span`, `std::jthread`. |
| **C++23** | 2023 | `std::expected`, `std::mdspan`, `std::print`, deducing `this`. |

**This book teaches C++20**, because it is the version your compiler already supports with `-std=c++20` and because concepts and ranges mark a real change in how you write and constrain generic code. Where C++23 has improved something, the text says so.

Two standards deserve a closer look:

**C++11 was a reinvention.** Before it, C++ looked like a language with classes bolted onto C — you wrote `new` and `delete` by hand, loops were verbose, and there was no standard way to signal "this value is optional". C++11 added the pieces that make the language feel modern: `auto` for type deduction, range-`for` for iterating, lambdas for short functions, and smart pointers that free memory automatically. Almost every "modern C++" habit you will learn traces back to this release.

**C++20 made the compiler check your intent.** Concepts let you write a constraint on a template — "T must be an integer-like type" — so that misuse produces a readable error at the point of call instead of a wall of template tracebacks three pages deep. It is the single biggest quality-of-life improvement for anyone writing generic code.

## What Makes C++ Fast

It is worth being precise about *why* C++ is fast, because "it is compiled" is only part of the answer. Many compiled languages are still far slower than C++. Four properties do the real work:

**1. Zero-cost abstractions.** This is Bjarne Stroustrup's guiding principle, usually quoted as: *what you don't use, you don't pay for; and what you do use, you couldn't hand-code any better.* A `vector`, a [lambda](glossary.md#lambda), a template function — none of them add runtime overhead you would not have written yourself. The abstraction is paid for at compile time, not run time.

**2. No runtime in the way.** There is no garbage collector pausing your program, no virtual machine interpreting instructions, no interpreter loop. When the program runs, the CPU executes your instructions directly.

**3. [Value semantics](glossary.md#value-semantics) by default.** Objects live on the stack unless you ask otherwise, so a small object costs one allocation-free construction and is destroyed automatically when it goes out of scope. No reference counting, no indirection.

**4. Compile-time computation.** Anything the compiler can work out in advance, it works out in advance — and then hard-codes the result.

```cpp
#include <iostream>
using namespace std;

constexpr int square(int x) { return x * x; }   // evaluated during compilation

int main()
{
  constexpr int area = square(5);   // the compiler writes 25 directly into the code
  int runtime = area + 1;
  cout << area << " " << runtime << "\n";
}
```

**Output:**
```text
25 26
```

`square(5)` is never actually *called* at run time. The compiler computed it during compilation, so the generated program contains the constant `25` — there is no function-call cost to pay at all. That is a zero-cost abstraction in its simplest visible form.

## The C++ Type System and Memory Model

Two ideas underpin everything else in this book, so it is worth meeting them early.

### Static, Strong Typing

C++ checks types at **compile time**. Every variable has a fixed type, the compiler knows it before the program runs, and a mismatch — assigning text to an `int`, calling a function with the wrong arguments — is an error before you ever execute anything.

This is what makes the compiler such a valuable debugging tool: a whole class of bugs simply cannot survive compilation. It also means types carry real information. When you see `double getArea()`, you know what comes back; when you see `Rectangle&`, you know you are working with an existing object rather than a copy.

### Storage Duration: Stack, Heap, and Static

Where a value lives determines how long it exists, how fast it is to reach, and who is responsible for cleaning it up:

| Storage | Created / destroyed | Speed | Who cleans up |
|---|---|---|---|
| **Stack** | Automatically, on entering and leaving a scope | Fastest | The language, automatically |
| **Heap** | On demand (`new`, `make_unique`) | Slower | You — or a [smart pointer](glossary.md#smart-pointer) |
| **Static / global** | Once, before `main()` starts | Fast | The language, at program exit |

```cpp
#include <iostream>
#include <memory>
using namespace std;

int main()
{
  int onStack = 40;                    // automatic storage: gone when main() returns
  auto onHeap = make_unique<int>(2);   // dynamic storage: freed automatically
  cout << onStack + *onHeap << "\n";
}
```

**Output:**
```text
42
```

The `unique_ptr` on the second line is doing something remarkable: it owns a heap-allocated value and guarantees it is released when it goes out of scope. That guarantee — *resources are cleaned up by going out of scope* — is called **RAII** (Resource Acquisition Is Initialization), and it is the single most important design idea in modern C++. Chapters 6, 8, and 12 are built around it.

## Modern C++: What Changed After 2011

If you have seen C++ described as dated or unsafe, the person was probably describing pre-2011 C++. Modern C++ looks quite different:

- **Smart pointers** (`unique_ptr`, `shared_ptr`) replaced most hand-written `new` and `delete`.
- **The standard library** provides vectors, maps, strings, and algorithms, so you rarely write manual [array](glossary.md#array) or sorting code.
- **Range-`for` and `auto`** removed a great deal of boilerplate.
- **Lambdas** let you write short functions inline, exactly where they are used.
- **Move semantics** let expensive objects be transferred instead of copied.

The practical rule this book follows is: *reach for the standard library first, and manage memory through RAII rather than by hand.* Here is the same idea in code:

```cpp
#include <iostream>
#include <vector>
#include <numeric>
#include <algorithm>
using namespace std;

int main()
{
  vector<int> v = {5, 2, 9, 1};
  int sum = accumulate(v.begin(), v.end(), 0);
  int biggest = *max_element(v.begin(), v.end());
  cout << "sum=" << sum << " max=" << biggest << "\n";
}
```

**Output:**
```text
sum=17 max=9
```

Four lines of declarations, no manual memory management, no loops, and no risk of an off-by-one error. The same program in raw C with manual arrays would be several times longer and considerably easier to get wrong.

## C++ in the Real World

C++ is not popular because it is fashionable — it is popular because it is fast and it runs everywhere. Some of the software you use daily is built with it:

| Domain | Examples built with C++ |
|---|---|
| **Game engines** | Unreal Engine, id Tech, Source Engine |
| **Web browsers** | Large parts of Chrome and Firefox |
| **Compilers** | GCC, LLVM/Clang, the toolchains that build everything else |
| **Databases** | MySQL, MongoDB, Redis |
| **Operating systems** | Parts of Windows, macOS (XNU), Linux kernel modules |
| **Creative software** | Adobe Photoshop and the Creative Suite, Autodesk Maya |
| **Finance** | High-frequency and algorithmic trading systems |
| **Embedded & automotive** | Robotics (ROS), ECUs, safety-critical systems |
| **Scientific computing** | Physics simulation, numerical libraries |

Notice the pattern: C++ appears wherever a delay of even a few microseconds matters, or where software must run on hardware that a garbage-collected language cannot reach. The compilers that build *other* languages are themselves largely written in C++ — which tells you something about the trust placed in it.

## From Idea to Program

![Flow chart from problem to algorithm to source code to compiler to machine code to output](images/fig-idea-to-program-flow.svg)

*Programming is the process of turning an idea into instructions a computer can execute.*

## Key People Who Shaped Computing

| Person | Contribution |
|---|---|
| Ada Lovelace | Early algorithmic thinking (Analytical Engine) |
| John Backus / IBM team | FORTRAN (early high-level language) |
| John McCarthy | LISP |
| Ken Thompson & Dennis Ritchie | Unix (Bell Labs) |
| Dennis Ritchie | C language |
| Bjarne Stroustrup | C++ |
| Linus Torvalds | Linux kernel |

## More 20th-Century Developments

- **ARPANET (late 1960s/1970s):** early network that influenced the Internet.
- **Graphical user interfaces (GUIs):** made computers easier for non-specialists.
- **Object-oriented ideas:** languages like Simula influenced later designs, including C++.
- **GNU project (1980s):** helped build free software tools used with Linux.
- **Open standards and compilers:** made it easier to write portable programs across systems.

## The Machines That Made Modern Computing

- **IBM:** a major force in punch-card systems, mainframes, and later the IBM PC era. Many early business and scientific computing workflows were built around IBM systems.
- **PDP-7 (DEC):** a minicomputer important in Unix history. Ken Thompson and Dennis Ritchie worked on early Unix at Bell Labs on a PDP-7.
- **PDP-11 (DEC):** popular minicomputer where Unix and C development became influential.
- **VAX (DEC):** later family of computers that ran Unix and other systems; common in universities and companies.

These machines show the transition from large centralized computers to smaller systems that supported interactive programming and portable software.

## Memory, Storage, and Input/Output

Computer history is also a story of better storage and I/O:

- **Punch cards/paper tape:** early input methods.
- **Magnetic tape/disks:** stored larger programs and data.
- **Terminals/keyboards/screens:** replaced batch-only workflows with interactive use.
- **RAM + CPU + storage:** the basic model students still learn today.

Understanding this helps when learning C++: variables, memory, files, and performance are connected to how computers actually work.

## Hardware and Software

![Diagram showing hardware and software working together](images/fig-hardware-software.svg)

*Hardware is the physical machine; software is the set of instructions that runs on it.*

- **Hardware:** CPU, memory, storage, input/output devices.
- **System software:** operating systems, compilers, linkers, shells.
- **Application software:** programs users run (editors, browsers, games, tools).
- **Your C++ program:** source code you write, then compile into an executable.

## Programming Paradigms

As languages evolved, programmers developed different styles:

- **Procedural:** step-by-step instructions and functions (C is a classic example).
- **Object-oriented:** data + behavior in objects/classes (C++ supports this).
- **Generic:** write reusable code for many types (C++ templates).
- **Functional style features:** lambdas/algorithms are also used in modern C++.

C++ is useful for beginners because it exposes multiple paradigms and core computer science ideas.

## Why This History Matters

- It explains why **low-level concepts** (memory, CPU, compilation) still matter in C++.
- It shows why **Unix/Linux** tools are common in programming courses and industry.
- It helps you understand why C was created and why C++ added higher-level features.

## How to Use This Book

The book is arranged in four passes, and each one assumes the last:

| Part | Chapters | What you learn |
|---|---|---|
| **Language basics** | 1–6 | Toolchain, variables, control flow, functions, arrays, pointers |
| **Object-oriented C++** | 7–10 | Enums, structs, classes, inheritance, polymorphism, `static` |
| **Modern C++** | 11–15 | Namespaces, conversions, smart pointers, operators, templates, exceptions |
| **Practice** | Appendix | Mini projects, answers to every exercise, reference material |

A realistic pace is **one chapter per session**, doing every exercise before you look at its answer. If a chapter takes two sessions, that is fine — chapters 4, 6, 9, and 14 are genuinely harder than the rest and deserve the extra time.

Three habits make the difference between readers who finish and readers who do not:

1. **Type the examples.** Copying is not typing; retyping forces you to notice every semicolon and brace. It feels slower and it is faster.
2. **Break things on purpose.** Delete a semicolon, change a type, pass the wrong argument — then read what the compiler says. You learn far more from a deliberate error than from a correct program you never questioned.
3. **Do the exercises without the answers open.** The struggle of not knowing is where the learning happens. The answers exist to check you, not to replace you.

## Tips for Learning to Program

- **Type the code yourself.** Don't only read examples — a program you have never typed is a program you have never really seen.
- **Start small.** Change one thing, compile, run. One variable at a time.
- **Read errors carefully, top to bottom.** The first error message is almost always the real one; the rest are usually consequences of it. Compilers report the line where they *noticed* the problem, which is often the line after the mistake.
- **Learn to read the error, not to fear it.** An error message is the compiler trying to tell you precisely what it expected. It is an ally with a blunt manner.
- **Use simple, specific names.** `totalScore` beats `ts`; `i` for a loop counter is fine, `x` for anything and everything is not.
- **Compile often.** A program you have been editing for an hour without compiling has an hour of undiscovered errors. Save, compile, fix, repeat.
- **Practice a little, often.** Programming is a physical skill, like an instrument — twenty focused minutes daily beats a five-hour Sunday session you skip next week.
- **Struggle before you look.** Give a hard problem a genuine twenty minutes before checking anything. If you then need help, you will understand the help.
- **Read other people's code.** Your own code always makes sense to you; other people's teaches you new shapes.

Use this book as a step-by-step introduction: read in order, run every example, and experiment by making small changes. When you finish, the appendix projects are the bridge from following instructions to building something of your own.
