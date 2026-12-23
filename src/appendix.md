# Appendix

## A. Fundamental Types

| Type | Typical Size | Typical Range / Use |
|---|---:|---|
| `bool` | 1 byte | `true` or `false` |
| `char` | 1 byte | Character / small integer |
| `short` | 2 bytes | Small integer |
| `int` | 4 bytes | Integer |
| `long` | 4 or 8 bytes | Large integer |
| `long long` | 8 bytes | Very large integer |
| `float` | 4 bytes | ~7 digits precision |
| `double` | 8 bytes | ~15 digits precision |
| `long double` | 8 or 16 bytes | Extended precision |

> Actual sizes/ranges are implementation-defined, except for the minimum guarantees defined by the C++ standard.

## B. Common Escape Sequences

| Escape | Meaning |
|---|---|
| `\n` | Newline |
| `\t` | Horizontal tab |
| `\\` | Backslash |
| `\"` | Double quote |
| `\'` | Single quote |
| `\0` | Null character |
| `\r` | Carriage return |

## C. Operator Precedence (Simplified)

| Precedence | Operators | Notes |
|---:|---|---|
| 1 | `::` | Scope resolution |
| 2 | `()` `[]` `.` `->` `++` `--` (postfix), `type()` `type{}` | Function call, subscript, member access, postfix inc/dec, functional cast |
| 3 | `++` `--` (prefix), `+` `-` `!` `~` `*` `&`, C-style cast, `sizeof`, `co_await`, `new`/`new[]`, `delete`/`delete[]` | Unary, cast, allocation, await |
| 4 | `.*` `->*` | Pointer-to-member |
| 5 | `*` `/` `%` | Multiplicative |
| 6 | `+` `-` | Additive |
| 7 | `<<` `>>` | Shift |
| 8 | `<=>` | Three-way comparison (C++20) |
| 9 | `<` `<=` `>` `>=` | Relational |
| 10 | `==` `!=` | Equality |
| 11 | `&` | Bitwise AND |
| 12 | `^` | Bitwise XOR |
| 13 | `\|` | Bitwise OR |
| 14 | `&&` | Logical AND |
| 15 | `\|\|` | Logical OR |
| 16 | `?:`, `=` `+=` `-=` `*=` `/=` `%=` `<<=` `>>=` `&=` `^=` `\|=`, `throw`, `co_yield` | Conditional, assignment/compound assignment, throw, yield |
| 17 | `,` | Comma |

## D. Common C++ Keywords (Selected)

`alignas`, `alignof`, `auto`, `bool`, `break`, `case`, `catch`, `char8_t`, `class`, `co_await`, `co_return`, `co_yield`, `concept`, `const`, `consteval`, `constexpr`, `constinit`, `continue`, `default`, `delete`, `do`, `double`, `else`, `enum`, `explicit`, `export`, `extern`, `false`, `float`, `for`, `friend`, `goto`, `if`, `inline`, `int`, `long`, `mutable`, `namespace`, `new`, `noexcept`, `nullptr`, `operator`, `private`, `protected`, `public`, `requires`, `return`, `sizeof`, `static`, `static_assert`, `struct`, `switch`, `template`, `this`, `throw`, `true`, `try`, `typedef`, `typename`, `union`, `unsigned`, `using`, `virtual`, `void`, `volatile`, `while`

## E. Useful Standard Headers (Starter List)

| Header | Purpose |
|---|---|
| `<iostream>` | Input/output streams (`std::cout`, `std::cin`) |
| `<string>` | `std::string` |
| `<vector>` | `std::vector` container |
| `<array>` | `std::array` fixed-size container |
| `<memory>` | Smart pointers (`std::unique_ptr`, `std::shared_ptr`) |
| `<utility>` | Utility helpers (`std::move`, `std::pair`) |
| `<tuple>` | `std::tuple` |
| `<cstdint>` | Fixed-width integer types |
| `<compare>` | Three-way comparison support |
| `<stdexcept>` | Standard exception types |

## F. Glossary

Every term used in this book is now defined in its own chapter: **[Glossary](glossary.md)**.

It covers the core vocabulary of the language as well as the C++20 terms that
previously lived in this section — [ADL](glossary.md#adl-argument-dependent-lookup), concepts, `constexpr`, `consteval`,
`constinit`, coroutines, move semantics, [SFINAE](glossary.md#sfinae), smart pointers, header guards,
and undefined behavior — each with a cross-reference back to the chapter that
explains it.

## G. C++20 Quick Notes (Selected)

This quick-reference section highlights a few C++20 features that are outside the main chapters' depth.

### `constinit`

`constinit` ensures a variable with static or thread storage duration is initialized at compile time. Unlike `const`/`constexpr`, it does **not** make the variable read-only.

```cpp
#include <array>

constinit int counter = 0; // initialized at compile time
// counter can still be modified later
```

### Ranges (Primer)

The Ranges library (`<ranges>`) adds range-based algorithms and composable views.

```cpp
#include <ranges>
#include <vector>
#include <iostream>

int main() {
  std::vector<int> v{1, 2, 3, 4, 5, 6};
  auto even = v | std::views::filter([](int n) { return n % 2 == 0; })
                | std::views::transform([](int n) { return n * 10; });

  for (int n : even) std::cout << n << ' '; // 20 40 60
}
```

### `std::span`

`std::span` (`<span>`) is a non-owning view over a contiguous sequence (array, `std::vector`, etc.) without copying.

```cpp
#include <span>
#include <vector>
#include <iostream>

void print(std::span<const int> values) {
  for (int n : values) std::cout << n << ' ';
}

int main() {
  int a[] = {1, 2, 3};
  std::vector<int> v{4, 5, 6};
  print(a); // array -> span
  print(v); // vector -> span
}
```

### Coroutines

A [coroutine](glossary.md#coroutine) is a function that can suspend and resume execution. C++20 adds the core language support:

- `co_await` suspends until an awaited operation is ready.
- `co_yield` produces a value and suspends (generator-style).
- `co_return` completes the coroutine.

```cpp
// Conceptual shape (actual coroutine types require promise/awaitable support)
task<int> load()
{
  int value = co_await read_async();
  co_return value;
}
```

C++20 provides the language keywords and low-level support in `<coroutine>`, but common higher-level types (such as tasks/generators) are usually provided by libraries (and later standards added more library support).

## H. About the Author

**Esmaeel** created this book as a personal, beginner-friendly introduction to modern C++ programming for CS students.

The goal is simple: keep explanations clear, examples short, and topics easy to find when you need a quick refresher.

## I. Sources and Acknowledgments

This reference was informed by these and other C++ resources:

- Mikael Olsson, *C++20 Quick Syntax Reference* (Apress)
- [cppreference.com](https://en.cppreference.com/) (C++ language and library reference)
- [isocpp.org](https://isocpp.org/) (ISO C++ Foundation resources and guidelines)
- [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- [Bjarne Stroustrup's C++ page](https://www.stroustrup.com/C++.html)
- [wg21.link](https://wg21.link/) (ISO C++ committee papers and drafts)
- Compiler documentation (GCC, Clang, MSVC) for toolchain-specific behavior and support
