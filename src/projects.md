# Mini Projects

These small projects combine ideas from multiple chapters. Try building them yourself before looking at solutions.

## Project 1: Simple Calculator

**Uses:** variables, operators, input/output, `if`/`switch`, functions.

**Goal:** Read two numbers and an operator (`+ - * /`) and print the result.

```cpp
#include <iostream>
using namespace std;

double calculate(double a, double b, char op) {
  switch (op) {
    case '+': return a + b;
    case '-': return a - b;
    case '*': return a * b;
    case '/': return b != 0 ? a / b : 0;
    default: return 0;
  }
}

int main() {
  double a, b;
  char op;
  cout << "Enter: number operator number (e.g. 5 + 3): ";
  cin >> a >> op >> b;

  if (op == '/' && b == 0) {
    cout << "Error: division by zero\n";
  } else {
    cout << "Result: " << calculate(a, b, op) << "\n";
  }
}
```

**Expected output (example):**
```text
Enter: number operator number (e.g. 5 + 3): 5 + 3
Result: 8
```

**Try improving it:** add a loop so the calculator runs multiple times.

## Project 2: Gradebook

**Uses:** arrays/vectors, loops, functions, conditions.

**Goal:** Store student scores, compute average, and print a grade.

```cpp
#include <iostream>
#include <vector>
using namespace std;

double average(const vector<int>& scores) {
  int sum = 0;
  for (int s : scores) sum += s;
  return scores.empty() ? 0 : static_cast<double>(sum) / scores.size();
}

char letterGrade(double avg) {
  if (avg >= 90) return 'A';
  if (avg >= 80) return 'B';
  if (avg >= 70) return 'C';
  if (avg >= 60) return 'D';
  return 'F';
}

int main() {
  vector<int> scores = {85, 90, 78, 92};
  double avg = average(scores);

  cout << "Average: " << avg << "\n";
  cout << "Grade: " << letterGrade(avg) << "\n";
}
```

**Expected output:**
```text
Average: 86.25
Grade: B
```

**Try improving it:** read scores from user input with `cin`.

## Project 3: Simple Contact List

**Uses:** structs/classes, vectors, strings, loops, functions.

**Goal:** Store and display contacts.

```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

struct Contact {
  string name;
  string phone;
};

void printContacts(const vector<Contact>& contacts) {
  for (const auto& c : contacts) {
    cout << c.name << " - " << c.phone << "\n";
  }
}

int main() {
  vector<Contact> contacts = {
    {"Amina", "555-0101"},
    {"Omar", "555-0202"}
  };

  contacts.push_back({"Sara", "555-0303"});
  printContacts(contacts);
}
```

**Expected output:**
```text
Amina - 555-0101
Omar - 555-0202
Sara - 555-0303
```

**Try improving it:** add a menu (add/list/search/exit) and a search function.

## Project 4: Number Guessing Game

**Uses:** loops, conditions, variables, input/output.

**Goal:** Guess a secret number.

```cpp
#include <iostream>
using namespace std;

int main() {
  int secret = 7;
  int guess = 0;

  cout << "Guess the number (1-10): ";
  while (cin >> guess) {
    if (guess == secret) {
      cout << "Correct!\n";
      break;
    } else if (guess < secret) {
      cout << "Too low. Try again: ";
    } else {
      cout << "Too high. Try again: ";
    }
  }
}
```

**Try improving it:** use a random number and count attempts.

## Project 5: Simple Bank Account (Class)

**Uses:** classes, methods, encapsulation, conditions.

```cpp
#include <iostream>
using namespace std;

class BankAccount {
  double balance = 0;
public:
  void deposit(double amount) { if (amount > 0) balance += amount; }
  void withdraw(double amount) {
    if (amount > 0 && amount <= balance) balance -= amount;
    else cout << "Invalid withdraw\n";
  }
  void print() const { cout << "Balance: " << balance << "\n"; }
};

int main() {
  BankAccount acc;
  acc.deposit(100);
  acc.withdraw(30);
  acc.print(); // Balance: 70
}
```

**Try improving it:** add account owner name and a transaction menu.

## Project 6: Save Notes to a File (File I/O)

**Uses:** strings, file streams, input/output.

**Goal:** Write a note to a file and read it back.

```cpp
#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
  ofstream out("notes.txt");
  out << "Learn C++ step by step\n";
  out.close();

  ifstream in("notes.txt");
  string line;
  while (getline(in, line)) {
    cout << line << "\n";
  }
}
```

**Expected output:**
```text
Learn C++ step by step
```

**Try improving it:** ask the user for a note with `getline(cin, line)` and append multiple notes.

## Project 7: Simple Todo List (in memory)

**Uses:** vector, strings, loops, functions, menu.

```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

void show(const vector<string>& todos) {
  for (size_t i = 0; i < todos.size(); i++) {
    cout << i + 1 << ". " << todos[i] << "\n";
  }
}

int main() {
  vector<string> todos;
  todos.push_back("Study C++");
  todos.push_back("Do exercises");
  show(todos);
}
```

**Expected output:**
```text
1. Study C++
2. Do exercises
```

**Try improving it:** add a menu for add/remove/list/quit.
