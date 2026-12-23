# Getting Started

![Getting Started banner showing a Hello World program compiled and run in a terminal](images/banner-01.svg)

*From a source file to a running program: write code, compile it, then execute the result.*

This chapter gets your C++ environment ready and walks you through building and running your first program.

## Setting Up a C++20 Environment (Linux)

To begin developing in C++, you need a text editor and a C++ compiler. On Linux, the most common setup is **Visual Studio Code** with **GCC (`g++`)** or **Clang (`clang++`)**.

1. **Install a compiler** (Debian/Ubuntu example):
   ```sh
   sudo apt update
   sudo apt install build-essential gdb
   ```
   This installs `g++`, `gcc`, and common build tools. For Clang, also install `clang`.
2. **Install Visual Studio Code** and add the **C/C++** extension (Microsoft) for IntelliSense, debugging, and build tasks.
3. **Open a project folder** in VS Code and create your source files there.

You can also use another editor (Vim, Neovim, CLion, Qt Creator, etc.). The commands below are Linux/VS Code examples, but the C++ code in this book is portable.

### Minimal VS Code Build Task (g++)

Create `.vscode/tasks.json` in your project folder:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "build active file (g++ C++20)",
      "type": "shell",
      "command": "g++",
      "args": [
        "-std=c++20",
        "-Wall",
        "-Wextra",
        "-pedantic",
        "-g",
        "${file}",
        "-o",
        "${fileDirname}/${fileBasenameNoExtension}"
      ],
      "group": { "kind": "build", "isDefault": true },
      "problemMatcher": ["$gcc"]
    }
  ]
}
```

Then open a `.cpp` file and run **Terminal ➤ Run Build Task** (or `Ctrl+Shift+B`). For debugging, configure a `launch.json` that runs the compiled program (the C/C++ extension can generate a starter configuration).

## Creating a Source File

Create a plain text file with a `.cpp` extension, for example `MyApp.cpp`. In VS Code, open your folder, create `MyApp.cpp`, and save it.

## Basic Terms

- **Source code:** the text you write in a `.cpp` file.
- **Compiler:** a program that translates source code into machine code.
- **Executable:** the program file you can run.
- **Statement:** an instruction that ends with `;`.
- **Variable:** a named place to store a value.
- **Type:** the kind of value a variable stores (like `int` or `double`).
- **Bug:** a mistake in a program. Debugging means finding and fixing it.

## Selecting the C++20 Standard

When compiling from a terminal, pass the C++20 flag explicitly:

```sh
# GCC
g++ -std=c++20 -Wall -Wextra -pedantic MyApp.cpp -o MyApp

# Clang
clang++ -std=c++20 -Wall -Wextra -pedantic MyApp.cpp -o MyApp
```

In VS Code, you can build from the integrated terminal with the same command. If you use VS Code build tasks (`tasks.json`), make sure the `args` include `-std=c++20`.

## Hello World

The entry point of a C++ program is the `main()` function.

```cpp
int main() {}
```

To print text, include the `<iostream>` header and write to `std::cout`:

```cpp
#include <iostream>

int main()
{
  std::cout << "Hello World";
}
```

### Understanding This Program

- `#include <iostream>` gives access to input/output tools such as `std::cout`.
- `int main()` is where program execution begins.
- `{ ... }` marks the start and end of the function body.
- `std::cout << "Hello World";` prints text to the terminal.
- `;` ends a statement (like a period at the end of a sentence).
- `return 0;` (optional in `main`) tells the operating system the program finished successfully. If you leave it out, `main` returns `0` automatically.

![Diagram showing basic structure of a C++ program](images/fig-program-structure.svg)

*Basic parts of a small C++ program.*

### `\n` vs `endl`

Both create a new line. For beginners, `\n` is the simple choice.

```cpp
#include <iostream>
using namespace std;

int main() {
  cout << "Hello\n";
  cout << "Hello" << endl; // also prints a new line
}
```

### Common Beginner Mistakes

- **Missing semicolon:** `std::cout << "Hello"` must end with `;`.
- **Wrong case:** C++ is case-sensitive (`Main` is not `main`).
- **Missing header:** if you use `std::cout`, include `<iostream>`.
- **Forgetting to compile:** after changing code, compile again before running.

```cpp
// Example mistake: missing semicolon
std::cout << "Hello World"  // compile error
```

## Using the Standard Namespace

You can use a `using` directive to avoid repeating `std::` (for example, `using namespace std;`). This is convenient in small examples, but avoid it in headers or large codebases because it can introduce name collisions. In larger programs, prefer qualified names like `std::cout` or limited `using` declarations.

```cpp
#include <iostream>
using namespace std;

int main()
{
  cout << "Hello World";
}
```

## Code Style in This Book

To keep beginner examples short, many programs use `using namespace std;`. In real projects, prefer this style:

```cpp
#include <iostream>

int main() {
  std::cout << "Hello World\n";
}
```

**Rule of thumb:** use `std::` in headers and larger programs; `using namespace std;` is acceptable for small learning examples.

## Compile and Run

![Diagram showing the compile-and-run flow from source code to executable to console output](images/fig-compile-run.svg)

*The compiler turns `main.cpp` into an executable; running that executable produces the program's output.*

Compile and run from a Linux terminal (or the VS Code integrated terminal):

```sh
g++ -std=c++20 -Wall -Wextra -pedantic MyApp.cpp -o MyApp
./MyApp
```

With Clang, the command is the same shape:

```sh
clang++ -std=c++20 -Wall -Wextra -pedantic MyApp.cpp -o MyApp
./MyApp
```

The program prints `Hello World`.

## Example: Variables and Output

```cpp
#include <iostream>
using namespace std;

int main() {
  int age = 20;
  double gpa = 3.5;

  cout << "Age: " << age << "\n";
  cout << "GPA: " << gpa << "\n";
}
```

## Newlines and Spaces

Use `\n` to move to a new line. Spaces inside quotes are printed exactly as written.

```cpp
#include <iostream>
using namespace std;

int main() {
  cout << "Line 1\n";
  cout << "Line 2\n";
  cout << "A B C\n";
}
```

## Example: Input and Output

This example reads a name and prints a greeting:

```cpp
#include <iostream>
#include <string>
using namespace std;

int main() {
  string name;
  cout << "Enter your name: ";
  cin >> name;
  cout << "Hello, " << name << "!\n";
}
```

## Comments

Comments document code and are ignored by the compiler.

```cpp
// single-line comment

/* multi-line
comment */
```

## Reading Compiler Errors

When a program has a mistake, the compiler prints an error message. Read it from top to bottom:

- the **file name and line number** show where to look
- the **message** describes what went wrong
- fix the first error first, then compile again

![Diagram showing the beginner workflow: edit code, compile, run, fix errors, repeat](images/fig-edit-compile-run.svg)

*Programming is a loop: write code, compile it, run it, and fix errors.*

Example workflow:

```sh
# edit code -> compile -> run -> repeat
g++ -std=c++20 -Wall -Wextra -pedantic MyApp.cpp -o MyApp
./MyApp
```

## Useful Linux Commands for Beginners

```sh
pwd        # show current folder
ls         # list files
mkdir cpp  # create folder
cd cpp     # enter folder
nano main.cpp  # edit file (simple editor)
g++ -std=c++20 main.cpp -o main
./main
```

## A Slightly Bigger First Program

```cpp
#include <iostream>
using namespace std;

int main() {
  int a = 5;
  int b = 7;
  int sum = a + b;

  cout << "a = " << a << "\n";
  cout << "b = " << b << "\n";
  cout << "sum = " << sum << "\n";
}
```

**What to notice:** the program declares variables, calculates a result, and prints it step by step.

## Practice

Try these small changes:

1. Change the message to print your name.
2. Print two lines using `\n`.
3. Add a comment explaining what your program does.
4. Create a second variable and print it.
5. Change the numbers in the program and predict the output before running.

```cpp
#include <iostream>
using namespace std;

int main() {
  // Prints a short message
  cout << "Hello, CS student!\n";
  cout << "Welcome to C++20.\n";
}
```

## What You Learned

- How to check that `g++` or `clang++` is installed on Linux.
- How to compile with the C++20 standard: `g++ -std=c++20 main.cpp -o app`.
- The edit → compile → run loop, and why you repeat it.
- The basic parts of a program: `#include`, `using namespace std;`, `main()`, `cout`, `cin`.
- The difference between `//` line comments and `/* */` block comments.
- How to use `\n` for newlines and how whitespace is ignored by the compiler.
- How to read a compiler error and find the real line of the mistake.
- Useful beginner commands: `ls`, `cd`, `pwd`, `mkdir`, `rm`.

## Exercises

1. Write a program that prints your name and three things you like. *(Hint: three separate `cout` statements.)*
2. Print a small rectangle of asterisks, 3 rows of 5 characters each. *(Expected: three lines of `*****`.)*
3. Remove the semicolon from one `cout` line, compile, and read the error message. Then put it back. *(Hint: errors are often reported on the line *after* the actual mistake.)*
4. Ask the user for their age with `cin` and print how old they will be in 10 years. *(Expected: entering `20` prints `30`.)*
5. Predict the output of this program **before** running it, then check yourself.

```cpp
#include <iostream>
using namespace std;

int main() {
  int a = 5;
  int b = 7;
  cout << a + b << "\n";
  cout << a * b << "\n";
  cout << a << b << "\n";
}
```

*(Expected: `12`, `35`, `57`.)*
