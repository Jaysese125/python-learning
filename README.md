# 🐍 My Python Learning Journey

Welcome to my Python learning repository!

This repository documents my journey of learning Python from scratch. I am following the **freeCodeCamp Python Certification** curriculum through hands-on lessons, coding challenges, and practical projects.

My goal is to understand Python fundamentals and develop the ability to write programs independently rather than relying on AI to generate my code.

## 📂 Repository Structure

```text
.
├── README.md
│
├── .vscode/
│   └── settings.json
│
├── Install_Python/
│   ├── 01_How_Do_You_Install_Configure_and_Use_Python_in_Your_Local_Environment/
│   ├── 02_Python_Installation_Review/
│   └── 03_Python_Installation_Quiz/
│
├── Loops_and_Sequences/
│   ├── 01_Working_with_Loops_and_Sequences/
│   │   ├── working_with_loops.png
│   │   ├── How_Do_Loops_Work/
│   │   ├── What_Are_Lambda_Functions_and_How_Do_They_Work/
│   │   ├── What_Are_Lists_and_How_Do_They_Work/
│   │   ├── What_Are_List_Comprehensions_and_What_Are_Some_Useful_Functions_to_Work_with_Lists/
│   │   ├── What_Are_Ranges_and_How_Can_You_Use_Them_in_a_Loop/
│   │   ├── What_Are_Some_Common_Methods_for_Tuples/
│   │   ├── What_Are_Some_Common_Methods_Used_For_Lists/
│   │   ├── What_Are_the_Enumerate_and_Zip_Functions_and_How_Do_They_Work/
│   │   └── What_Are_Tuples_and_How_Do_They_Work/
│   │
│   └── 02_Build_a_PIN_Extractor/
│       ├── notes.md
│       ├── pinextractor.png
│       └── pinextractor.py
│
└── Python_Basics/
    ├── 01_Introduction_to_Python/
    ├── 02_Variables_and_Data_Types/
    ├── 03_Report_card_printer/
    ├── 04_Introduction_to_Strings/
    ├── 05_Build_an_Employee_Profile_Generator/
    ├── 06_Build_an_Employee_Profile_Validation/
    ├── 07_Numbers_and_Mathematical_Operations/
    ├── 08_Build_a_Bill_Splitter/
    ├── 09_Booleans_and_Conditionals/
    ├── 10_Build_a_Movie_Ticket_Booking_Calculator/
    ├── 11_Build_a_Travel_Weather_Planner/
    ├── 12_Understanding_Function_and_Scope/
    ├── 13_Build_a_Kitchen_Inventory_Tracker/
    ├── 14_Build_an_Apply_Discount_Function/
    ├── 15_Build_a_Caesar_Cipher/
    ├── 16_Build_an_RPG_Character/
    ├── 17_Python_Basics_Review/
    └── 18_Python_Basics_Quiz/
```

## 📚 Repository Contents

Each lesson contains learning materials and exercises.

- 📝 `notes.md` – Personal documentation of concepts, syntax, examples, and lessons learned.
- 💻 `.py` – Python practice scripts and project solutions.
- 📸 `.png` – Screenshots documenting exercises, challenges, and assessments.

## 🗺️ Course Progress

### 1. Install Python
- [x] **01 – How Do You Install, Configure, and Use Python?**
- [x] **02 – Python Installation Review**
- [x] **03 – Python Installation Quiz** (Score: 10/10)

### 2. Python Basics
- [x] **01 to 16** – Completed all lessons and workshops including Variables, Strings, Math, Booleans, Conditionals, and Functions.
- [x] **17 – Python Basics Review**
- [x] **18 – Python Basics Quiz** (Score: 19/20)

### 3. Loops and Sequences

This section introduces Python sequences and prepares for working with loops and collection data types.

#### 01 – Working with Loops and Sequences

- [x] **How Do Loops Work?**
  - Using `for` loops to iterate over sequences.
  - Using `while` loops for conditional repetition.
  - Nesting loops.
  - Using `break` and `continue` to control loop flow.
  - Using the `else` clause with loops.

- [x] **What Are Lambda Functions and How Do They Work?**
  - Writing anonymous inline functions with `lambda`.
  - Using lambda with `filter()` and `map()`.
  - Best practices: don't assign lambda to a variable, don't write overly complex lambdas.
  - When to use `lambda` vs. `def`.

- [x] **What Are Lists and How Do They Work?**
  - Creating lists, accessing elements, and negative indexing.
  - Converting iterables using `list()` and `split()`.
  - Updating, deleting, and checking membership (`in`).
  - Working with nested lists, unpacking, and slicing.

- [x] **What Are List Comprehensions and What Are Some Useful Functions to Work with Lists?**
  - Creating lists in one line with list comprehension.
  - Conditional expressions in comprehensions (`if ... else` before `for`).
  - Filtering items with `filter()`.
  - Transforming items with `map()`.
  - Understanding the difference between `filter()` and `map()`.
  - Summing values with `sum()` and its optional `start` argument.
  - Avoiding shadowing built-in names like `sum`.

- [x] **What Are Ranges and How Can You Use Them in a Loop?**
  - Using the `range()` function with `start`, `stop`, and `step` arguments.
  - Generating sequences in decrementing order.
  - Converting ranges to lists.
  - Avoiding `TypeError` with floats and missing arguments.

- [x] **What Are the enumerate() and zip() Functions and How Do They Work?**
  - Using `enumerate()` to keep track of index and value in a loop.
  - Using the `start` argument with `enumerate()`.
  - Using `zip()` to iterate over multiple iterables in parallel.
  - Understanding enumerate and zip objects (iterators of tuples).

- [x] **What Are Some Common Methods Used for Lists?**
  - Adding elements using `append()`, `extend()`, and `insert()`.
  - Removing elements using `remove()`, `pop()`, and `clear()`.
  - Sorting and reversing using `sort()`, `sorted()`, and `reverse()`.
  - Finding elements using `index()`.

- [x] **What Are Tuples and How Do They Work?**
  - Creating tuples and understanding immutability.
  - Accessing elements using positive and negative indexing.
  - Using the `tuple()` constructor.
  - Unpacking tuples (including `*` operator and simultaneous assignment).
  - Returning tuples from functions.
  - Slicing and lexicographical comparison.
  - Choosing between tuples and lists.

- [x] **What Are Some Common Methods for Tuples?**
  - Counting occurrences using `count()`.
  - Finding index locations using `index()` (with optional start and stop arguments).
  - Returning sorted lists from tuples using `sorted()` (with `key` and `reverse` arguments).

#### 02 – Build a PIN Extractor
- [x] **Build a PIN Extractor**
  - Extracting hidden PINs from multi-line poems using `split()`, `enumerate()`, and string concatenation.
  - Handling edge cases when a line has fewer words than expected.
  - Scaling the function to accept a list of poems and return a list of PINs.
  - Bonus: reversing the process by recovering words from the PINs using `zip()`.

## 📊 Learning Progress

| Section | Progress |
|---|---|
| Install Python | 3/3 modules completed |
| Python Basics | 18/18 modules completed |
| Loops and Sequences | 10/10 modules completed |

## 🎯 My Goals

- [ ] Complete the freeCodeCamp Python Certification.
- [ ] Build at least 5 practical Python projects.
- [ ] Strengthen problem-solving and debugging skills.
- [ ] Become comfortable writing Python programs independently.
- [ ] Apply Python to scripting, automation, networking, and cybersecurity.

---
*This repository is a record of my progress, practice, mistakes, and improvements as I continue learning Python.* 🐍


```bash
git add .
git commit -m "Completed PIN Extractor workshop and updated README"
git push
```
# 🐍 My Python Learning Journey

Welcome to my Python learning repository!

This repository documents my journey of learning Python from scratch. I am following the **freeCodeCamp Python Certification** curriculum through hands-on lessons, coding challenges, and practical projects.

My goal is to understand Python fundamentals and develop the ability to write programs independently rather than relying on AI to generate my code.

## 📂 Repository Structure

```text
.
├── README.md
│
├── .vscode/
│   └── settings.json
│
├── Install_Python/
│   ├── 01_How_Do_You_Install_Configure_and_Use_Python_in_Your_Local_Environment/
│   ├── 02_Python_Installation_Review/
│   └── 03_Python_Installation_Quiz/
│
├── Loops_and_Sequences/
│   ├── 01_Working_with_Loops_and_Sequences/
│   │   ├── working_with_loops.png
│   │   ├── How_Do_Loops_Work/
│   │   ├── What_Are_Lambda_Functions_and_How_Do_They_Work/
│   │   ├── What_Are_Lists_and_How_Do_They_Work/
│   │   ├── What_Are_List_Comprehensions_and_What_Are_Some_Useful_Functions_to_Work_with_Lists/
│   │   ├── What_Are_Ranges_and_How_Can_You_Use_Them_in_a_Loop/
│   │   ├── What_Are_Some_Common_Methods_for_Tuples/
│   │   ├── What_Are_Some_Common_Methods_Used_For_Lists/
│   │   ├── What_Are_the_Enumerate_and_Zip_Functions_and_How_Do_They_Work/
│   │   └── What_Are_Tuples_and_How_Do_They_Work/
│   │
│   └── 02_Build_a_PIN_Extractor/
│       ├── notes.md
│       ├── pinextractor.png
│       └── pinextractor.py
│
└── Python_Basics/
    ├── 01_Introduction_to_Python/
    ├── 02_Variables_and_Data_Types/
    ├── 03_Report_card_printer/
    ├── 04_Introduction_to_Strings/
    ├── 05_Build_an_Employee_Profile_Generator/
    ├── 06_Build_an_Employee_Profile_Validation/
    ├── 07_Numbers_and_Mathematical_Operations/
    ├── 08_Build_a_Bill_Splitter/
    ├── 09_Booleans_and_Conditionals/
    ├── 10_Build_a_Movie_Ticket_Booking_Calculator/
    ├── 11_Build_a_Travel_Weather_Planner/
    ├── 12_Understanding_Function_and_Scope/
    ├── 13_Build_a_Kitchen_Inventory_Tracker/
    ├── 14_Build_an_Apply_Discount_Function/
    ├── 15_Build_a_Caesar_Cipher/
    ├── 16_Build_an_RPG_Character/
    ├── 17_Python_Basics_Review/
    └── 18_Python_Basics_Quiz/
```

## 📚 Repository Contents

Each lesson contains learning materials and exercises.

- 📝 `notes.md` – Personal documentation of concepts, syntax, examples, and lessons learned.
- 💻 `.py` – Python practice scripts and project solutions.
- 📸 `.png` – Screenshots documenting exercises, challenges, and assessments.

## 🗺️ Course Progress

### 1. Install Python
- [x] **01 – How Do You Install, Configure, and Use Python?**
- [x] **02 – Python Installation Review**
- [x] **03 – Python Installation Quiz** (Score: 10/10)

### 2. Python Basics
- [x] **01 to 16** – Completed all lessons and workshops including Variables, Strings, Math, Booleans, Conditionals, and Functions.
- [x] **17 – Python Basics Review**
- [x] **18 – Python Basics Quiz** (Score: 19/20)

### 3. Loops and Sequences

This section introduces Python sequences and prepares for working with loops and collection data types.

#### 01 – Working with Loops and Sequences

- [x] **How Do Loops Work?**
  - Using `for` loops to iterate over sequences.
  - Using `while` loops for conditional repetition.
  - Nesting loops.
  - Using `break` and `continue` to control loop flow.
  - Using the `else` clause with loops.

- [x] **What Are Lambda Functions and How Do They Work?**
  - Writing anonymous inline functions with `lambda`.
  - Using lambda with `filter()` and `map()`.
  - Best practices: don't assign lambda to a variable, don't write overly complex lambdas.
  - When to use `lambda` vs. `def`.

- [x] **What Are Lists and How Do They Work?**
  - Creating lists, accessing elements, and negative indexing.
  - Converting iterables using `list()` and `split()`.
  - Updating, deleting, and checking membership (`in`).
  - Working with nested lists, unpacking, and slicing.

- [x] **What Are List Comprehensions and What Are Some Useful Functions to Work with Lists?**
  - Creating lists in one line with list comprehension.
  - Conditional expressions in comprehensions (`if ... else` before `for`).
  - Filtering items with `filter()`.
  - Transforming items with `map()`.
  - Understanding the difference between `filter()` and `map()`.
  - Summing values with `sum()` and its optional `start` argument.
  - Avoiding shadowing built-in names like `sum`.

- [x] **What Are Ranges and How Can You Use Them in a Loop?**
  - Using the `range()` function with `start`, `stop`, and `step` arguments.
  - Generating sequences in decrementing order.
  - Converting ranges to lists.
  - Avoiding `TypeError` with floats and missing arguments.

- [x] **What Are the enumerate() and zip() Functions and How Do They Work?**
  - Using `enumerate()` to keep track of index and value in a loop.
  - Using the `start` argument with `enumerate()`.
  - Using `zip()` to iterate over multiple iterables in parallel.
  - Understanding enumerate and zip objects (iterators of tuples).

- [x] **What Are Some Common Methods Used for Lists?**
  - Adding elements using `append()`, `extend()`, and `insert()`.
  - Removing elements using `remove()`, `pop()`, and `clear()`.
  - Sorting and reversing using `sort()`, `sorted()`, and `reverse()`.
  - Finding elements using `index()`.

- [x] **What Are Tuples and How Do They Work?**
  - Creating tuples and understanding immutability.
  - Accessing elements using positive and negative indexing.
  - Using the `tuple()` constructor.
  - Unpacking tuples (including `*` operator and simultaneous assignment).
  - Returning tuples from functions.
  - Slicing and lexicographical comparison.
  - Choosing between tuples and lists.

- [x] **What Are Some Common Methods for Tuples?**
  - Counting occurrences using `count()`.
  - Finding index locations using `index()` (with optional start and stop arguments).
  - Returning sorted lists from tuples using `sorted()` (with `key` and `reverse` arguments).

#### 02 – Build a PIN Extractor
- [x] **Build a PIN Extractor**
  - Extracting hidden PINs from multi-line poems using `split()`, `enumerate()`, and string concatenation.
  - Handling edge cases when a line has fewer words than expected.
  - Scaling the function to accept a list of poems and return a list of PINs.
  - Bonus: reversing the process by recovering words from the PINs using `zip()`.

## 📊 Learning Progress

| Section | Progress |
|---|---|
| Install Python | 3/3 modules completed |
| Python Basics | 18/18 modules completed |
| Loops and Sequences | 10/10 modules completed |

## 🎯 My Goals

- [ ] Complete the freeCodeCamp Python Certification.
- [ ] Build at least 5 practical Python projects.
- [ ] Strengthen problem-solving and debugging skills.
- [ ] Become comfortable writing Python programs independently.
- [ ] Apply Python to scripting, automation, networking, and cybersecurity.

---
*This repository is a record of my progress, practice, mistakes, and improvements as I continue learning Python.* 🐍


```bash
git add .
git commit -m "Completed PIN Extractor workshop and updated README"
git push
```
