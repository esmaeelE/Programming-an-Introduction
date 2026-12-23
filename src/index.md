# Introduction to Programming with C++

![Introduction to Programming with C++ cover](images/cover.svg)

*A practical beginner's book for learning programming with modern C++.*

This book is an introduction to programming using C++. It is written for CS bachelor students and for anyone starting from zero: you learn the fundamentals of programming first, then build steadily toward C++ and its modern C++20 features.

The approach is deliberately hands-on. Every concept arrives with a short example you can compile and run, a figure that shows what is happening, and — at the end of each chapter — a summary of what you learned and five exercises to prove it. Nothing in this book is theoretical for its own sake.

## What You'll Be Able to Do

By the end of the fifteen chapters you should be able to:

- Write, compile, and debug C++20 programs from the Linux command line.
- Reason about how a program uses memory — the [stack](glossary.md#stack), the [heap](glossary.md#heap), pointers, and references.
- Design programs with classes, [inheritance](glossary.md#inheritance), and [polymorphism](glossary.md#polymorphism).
- Write generic code with templates, constrained with C++20 concepts.
- Handle errors with exceptions and prevent them with [RAII](glossary.md#raii) and smart pointers.
- Read a compiler error, find the real mistake, and fix it.

If you can do all of that, you have crossed the hardest threshold in programming: going from *reading* code to *writing* it.

## Why This Book

- **Beginner-friendly:** concepts are explained in plain language, one idea at a time, with no assumed background.
- **Every example is verified.** The book's C++ snippets are compiled automatically in CI — **120 complete programs** are checked on every change, so the code you copy actually builds.
- **Every exercise has an answer.** **75 exercises**, each with a worked solution and, where it applies, the exact output you should see.
- **76 hand-drawn figures** illustrate the ideas that are hard to see in code: the call stack, [object](glossary.md#object) layout, the build pipeline, and how computers evolved.
- **History is woven in**, not bolted on — the first pages trace computing from punch cards and IBM through Unix at Bell Labs, the PDP-7, VAX, and Linux, so you understand *why* the tools you use exist.
- **Modern from the start:** C++20 syntax and good habits, not the 1998 style that many introductions still teach.
- **Linux and VS Code focused**, with real commands rather than editor screenshots.

## How This Book Is Organized

![Roadmap showing the learning path: basics, functions/data, OOP, modern C++](images/fig-book-roadmap.svg)

*Learning path: start with basics, build confidence, then move to OOP and modern C++.*

| Part | Chapters | What you learn |
|---|---|---|
| **Language basics** | 1–6 | Toolchain, variables, control flow, functions, arrays, strings, pointers, references |
| **Object-oriented C++** | 7–10 | Enums, structs, unions, classes, constructors, inheritance, polymorphism, [`static`](glossary.md#static) |
| **Modern C++** | 11–15 | Namespaces, constants, conversions, smart pointers, [operator overloading](glossary.md#operator-overloading), templates, [preprocessor](glossary.md#preprocessor), exceptions |
| **Practice** | Appendix | Mini projects, all 75 answers, reference tables, glossary, sources |

The chapters build on each other, so if you are new to programming, read them in order. If you are reviewing a specific topic, use the **Contents** in the sidebar.

## What You'll Learn

- **Programming basics:** variables, input/output, operators, conditions, loops.
- **Core C++:** functions, arrays, strings, pointers, references.
- **Object-oriented programming:** structs, classes, constructors, inheritance, polymorphism.
- **Modern C++:** namespaces, `const`/[`constexpr`](glossary.md#constexpr), smart pointers, templates, exceptions, and C++20 features.
- **How computers work:** [compilation](glossary.md#compilation), memory, and the history that shaped the language.

## Who This Book Is For

- CS bachelor students in their first programming courses.
- Beginners learning C++ from scratch, with no prior experience required.
- Readers who want a clear, step-by-step C++20 introduction rather than a reference manual.

## What You Need

- A Linux system (Debian/Ubuntu is used throughout; any OS with a C++20 compiler will work).
- VS Code, or any editor you like.
- `g++` or `clang++`.

On Debian or Ubuntu, install a compiler with:

```sh
sudo apt update
sudo apt install g++
```

Confirm it works:

```sh
g++ --version
```

All examples in this book are compiled with the C++20 flag:

```sh
g++ -std=c++20 main.cpp -o app
./app
```

No previous C++ experience is required.

## C++20 Coverage (Scope)

This book focuses on core C++20 language syntax and commonly used library features.

- **Covered:** fundamentals, control flow, functions, pointers/references, classes/OOP, templates, exceptions/preprocessor, `constexpr`/[`consteval`](glossary.md#consteval)/[`constinit`](glossary.md#constinit), concepts/[`requires`](glossary.md#requires), designated initializers, three-way comparison (`<=>`), modules (intro), and `std::format` basics.
- **Not covered in depth:** ranges/views, coroutines, `std::span`, `std::source_location`, `<bit>`, concurrency library additions, and the full C++20 standard library. See the appendix for selected quick notes.

## Conventions Used in This Book

Knowing how to read the book makes it much faster to work through:

- **Chapter banner and lead line** — every chapter opens with a figure and one italic sentence summarizing the topic.
- **Figures** — diagrams accompany the ideas that are difficult to visualise from code alone.
- **`What You Learned`** — a checklist at the end of each chapter; use it to test whether you are ready to move on.
- **`Exercises`** — five per chapter, each with a hint and, where useful, the expected output.
- **Answers** — every exercise has a worked solution in [Answers to Exercises](answers.md).
- **`// error` comments** — mark code that is *meant* to fail, so you can see what a mistake looks like.

## Suggested Study Plan

- **Week 1:** Getting Started, Variables/Operators, Control Flow
- **Week 2:** Functions, Arrays/Strings
- **Week 3:** Pointers/References, Structs/Enums, Classes
- **Week 4:** Inheritance, Static, Namespaces/Constants
- **Week 5:** Smart pointers, templates, exceptions, mini projects

A realistic pace is one chapter per session. Chapters 4, 6, 9, and 14 are genuinely harder than the rest — if one takes two sessions, that is expected.

## Tips for Success

- Compile and run every example; do not only read it.
- Type the examples yourself rather than copying and pasting.
- Make small changes and observe what happens.
- When you get errors, read the **first** error message first — the rest are usually consequences of it.
- Keep a notebook of common mistakes and fixes.
- Do the exercises before opening the answers; the struggle is where the learning happens.

For the historical and technical background behind all of this — how C became C++, how compilation actually works, and what makes C++ fast — continue to the [Introduction](introduction.md).
