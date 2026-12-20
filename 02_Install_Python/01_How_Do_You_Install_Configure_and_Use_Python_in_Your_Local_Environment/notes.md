# Installing Python and Running Code Locally

## 1. Why Install Python Locally?

Throughout the freeCodeCamp workshops and labs, you will use the freeCodeCamp Python editor. However, installing Python on your own computer is important because it allows you to write, run, and test Python programs locally.

## 2. Downloading Python

The official website for downloading Python is:

[https://www.python.org/](https://www.python.org/)

To download Python:

1. Visit the official Python website.
2. Hover over **Downloads**.
3. Select the download option for your operating system.
4. Follow the installation instructions.

Python can be installed on Windows, macOS, and Linux.

### Installing Python on Windows

1. Visit [python.org](https://www.python.org/).
2. Hover over **Downloads**.
3. Select the current Windows download.
4. Download the Python Install Manager (`.msix` package).
5. Open the downloaded file and select **Install**.
6. After installation, the `python`, `py`, and `pymanager` commands should be available.
7. If prompted to add a directory to `PATH` for additional aliases, you can accept the optional prompt.

**Verify the installation:**

Open PowerShell or Command Prompt and run:

```powershell
python --version
```

To open the Python interactive shell:

```powershell
python
```

### Installing Python on macOS

1. Visit [python.org](https://www.python.org/).
2. Hover over **Downloads** and select the current macOS version.
3. Download the `.pkg` installer.
4. Open the downloaded installer.
5. Click **Continue** until you reach the Installation Type section.
6. Click **Install** and enter your password if necessary.
7. Wait for the installation to finish.
8. Open the newly created Python folder in your Applications directory.
9. Double-click `Install Certificates.command` and allow the terminal process to finish.
10. Check that the terminal displays `Successfully installed certifi` and `update complete`.

**Verify the installation:**

Open Terminal and run:

```bash
python3 --version
```

You can also try:

```bash
python --version
```

### Installing Python on Linux

Many Linux distributions, such as Ubuntu, Debian, and Fedora, already include Python.

Open a terminal and check the installed version:

```bash
python --version
```

Or:

```bash
python3 --version
```

If neither command shows a Python 3 version, look for the recommended installation method for your Linux distribution or find an appropriate package through the official Python website.

## 3. Verifying the Python Installation

After installing Python, you should verify that it works.

Use:

```bash
python --version
```

Or:

```bash
python3 --version
```

The command that displays your Python 3 version can be used to run Python programs.

You can also enter the Python interactive shell by running `python` or `python3`.

### Using `python` vs. `python3`

On some older macOS and Linux systems, the `python` command may refer to Python 2 instead of Python 3.

For example:

```text
Python 2.7.18
```

If this happens, use `python3` instead.

Python 2 has reached end-of-life and should not be used for new development.

## 4. What Is a Terminal?

A **terminal** is a text-based interface that allows you to interact with your computer by entering commands.

Common terminal applications include:

| Operating System | Terminal Application |
|---|---|
| Windows | Command Prompt or PowerShell |
| macOS | Terminal |
| Linux | GNOME Terminal, Konsole, or another terminal application |

You can use a terminal to execute Python commands, run scripts, and interact with your operating system.

---

# How to Run Python Scripts

## 5. Code Editors and IDEs

Before writing Python programs locally, you need a code editor or an IDE.

**IDE** stands for **Integrated Development Environment**. It combines development tools such as:

- Code editor
- Testing tools
- Terminal

One popular editor used for Python development is **Visual Studio Code (VS Code)**.

Download it here:

[https://code.visualstudio.com/download](https://code.visualstudio.com/download)

Other commonly used Python development tools include:

- PyCharm
- Spyder

## 6. Creating a Python File in VS Code

After installing VS Code:

1. Open VS Code.
2. Select **File → Open Folder**.
3. Choose or create a folder for your Python projects.
4. Open the Explorer panel on the left.
5. Select the **New File** icon.
6. Create a file named `main.py`.

The `.py` extension identifies a file as a Python source code file.

Example:

```python
print("Hello, world!")
```

## 7. Installing the Python Extension

VS Code supports Python development through Microsoft's official Python extension.

### Method A: Install Through VS Code

1. Open the Extensions view.
2. Press `Ctrl + Shift + X` on Windows or Linux.
3. Search for `Python`.
4. Find the extension named **Python** published by Microsoft.
5. Click **Install**.

### Method B: Install Through the Terminal

If the `code` command is available, you can install the extension using:

```bash
code --install-extension ms-python.python
```

On macOS, you may first need to open the Command Palette and run:

`Shell Command: Install 'code' command in PATH`

Then restart your terminal.

## 8. Selecting a Python Interpreter

The Python extension helps VS Code work with Python, but it does not include the actual Python interpreter.

A **Python interpreter** is the program that executes Python code. You must install Python separately.

To select an interpreter in VS Code:

1. Open a Python file or project folder.
2. Open the Command Palette.
3. Press `Ctrl + Shift + P` on Windows or Linux, or `Cmd + Shift + P` on macOS.
4. Search for `Python: Select Interpreter`.
5. Select an installed Python 3 version.

The selected interpreter should appear in the VS Code status bar.

## 9. Running a Python Script

There are different ways to run a Python script in VS Code.

### Method A: Run Button

1. Open your `.py` file.
2. Click the Run button (play icon) in the upper-right corner.
3. VS Code will open a terminal and execute your script.

For this example:

```python
print("Hello, world!")
```

The expected output is:

```text
Hello, world!
```

### Method B: Run Through the Terminal

You can also execute a Python file manually.

```bash
python main.py
```

Make sure the terminal is in the same directory as your Python file.

For example, if `main.py` is inside a folder named `python-projects`, navigate to that folder first:

```bash
cd python-projects
```

Then execute:

```bash
python main.py
```

On some macOS and Linux systems, you may need to use:

```bash
python3 main.py
```

**Important:** Use the command that works with your installed Python 3 interpreter.

---

# How to Use the Python Interactive Shell

## 10. What Is the Python Interactive Shell?

The **Python interactive shell** allows you to enter Python commands one at a time and immediately see their results.

It is useful when you want to:

- Test short pieces of code.
- Experiment with Python commands.
- Explore methods and functions.
- Check the result of an expression without creating a complete script.

### Opening the Interactive Shell

Open your terminal and enter:

```bash
python
```

Or:

```bash
python3
```

Use whichever command starts your installed Python 3 interpreter.

When the shell starts, you may see output similar to:

```text
Python 3.12.2
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

The `>>>` symbol is the Python prompt. It means the interpreter is ready for your input.

### Trying a Python Command

Enter:

```python
print("Hello, world!")
```

Expected output:

```text
Hello, world!
```

After executing the command, the shell returns to the `>>>` prompt so you can enter another command.

## 11. Understanding REPL

Python's interactive shell follows a process called **REPL**.

REPL stands for:

- **Read** – Reads the command you entered.
- **Evaluate** – Evaluates or executes the command.
- **Print** – Displays the result.
- **Loop** – Returns to the prompt and waits for another command.

This process repeats while the interactive shell is running.

## 12. Understanding Syntax Errors

If you enter invalid Python code, the interpreter displays an error message.

Example:

```python
something random
```

Possible output:

```text
SyntaxError: invalid syntax
```

A `SyntaxError` means Python cannot understand the code because it does not follow valid Python syntax.

## 13. Exiting the Interactive Shell

You can leave the Python interactive shell using:

```python
exit()
```

Other keyboard shortcuts include:

| Operating System | Shortcut |
|---|---|
| Windows | `Ctrl + Z`, then press `Enter` |
| macOS | `Ctrl + D` |
| Linux | `Ctrl + D` |

## 14. Interactive Shell vs. Python Script

| Interactive Shell | Python Script |
|---|---|
| Executes commands one at a time | Executes code saved in a file |
| Useful for quick experiments | Useful for longer programs |
| Does not require creating a `.py` file | Requires a Python file |
| Displays results immediately | Runs the saved program |

Use the interactive shell for small experiments. For longer programs or projects involving multiple files, use a code editor or IDE.

---

# Key Takeaways

- Python can be installed locally through the official [Python website](https://www.python.org/).
- Use `python --version` or `python3 --version` to check your Python installation.
- A terminal is a text-based interface for entering commands.
- VS Code is a popular code editor for Python development.
- The `.py` extension identifies Python source code files.
- The Python extension for VS Code is published by Microsoft.
- A Python interpreter is required to execute Python code.
- Use `python main.py` or `python3 main.py` to run a Python script.
- The Python interactive shell lets you execute commands one at a time.
- REPL stands for Read, Evaluate, Print, Loop.
- Use `exit()` to leave the interactive shell.

# Knowledge Check

## Lesson 1: Installing Python

1. **Which website can you use to download Python?**

   Answer: `python.org`

2. **How can you make additional aliases, such as `python3.14.exe`, available on Windows?**

   Answer: Accept the optional prompt to add the aliases directory to `PATH` when installing a runtime.

3. **What kind of file is downloaded for the Windows Python Install Manager?**

   Answer: An MSIX package file (`.msix`).

## Lesson 2: Running Python Scripts

1. **Which of the following is NOT a commonly used Python editor or IDE?**

   Answer: Clang.

2. **What does IDE stand for?**

   Answer: Integrated Development Environment.

3. **What command runs a Python script named `main.py`?**

   Answer: `python main.py`

## Lesson 3: Python Interactive Shell

1. **What is an interactive shell?**

   Answer: A program that lets you type commands one at a time and see the results.

2. **What does REPL stand for?**

   Answer: Read, Evaluate, Print, Loop.

3. **What is one way to leave the interactive shell?**

   Answer: Type `exit()` in the shell.