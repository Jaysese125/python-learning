# Python Installation Review

This lesson reviews the process of installing Python, verifying the installation, setting up a code editor, running Python scripts, and using the Python interactive shell.

## 1. Installing Python in Your Local Environment

The easiest way to install Python on Windows and macOS is to download the installer from the official Python website:

[https://www.python.org/](https://www.python.org/)

Most major Linux distributions, such as Ubuntu, Debian, and Fedora, already include Python.

### Installing Python on macOS

1. Download the `.pkg` installer from the official Python website.
2. Open the installer and follow the installation prompts.
3. When the installation finishes, open the Python folder in your Applications directory.
4. Double-click `Install Certificates.command`.
5. Allow the terminal process to finish.

### Installing Python on Windows

1. Download the Python Install Manager (`.msix` package) from the official Python website.
2. Open the downloaded package and select **Install**.
3. After installation, the `python`, `py`, and `pymanager` commands should be available.
4. If no Python runtime is installed, running `python` can install one automatically.
5. You may be prompted to add a directory to `PATH` for additional aliases, such as `python3.14.exe`. Accepting this optional prompt makes those aliases available.

### Installing Python on Linux

1. Open a terminal.
2. Check whether Python is already installed:

```bash
python --version
```

Or:

```bash
python3 --version
```

3. If neither command reports a Python 3 version, look for an installation package on the official Python website or follow the recommended installation method for your Linux distribution.

## 2. Verifying the Python Installation

After installation, check the Python version in your terminal:

```bash
python --version
```

You can also use:

```bash
python3 --version
```

### `python` vs. `python3`

On some older macOS and Linux systems, the `python` command may refer to Python 2 instead of Python 3.

For example, if this command:

```bash
python --version
```

displays:

```text
Python 2.7.18
```

use `python3` to run your Python code.

Python 2 has reached end-of-life and should not be used for new development.

## 3. What Is a Terminal?

A **terminal** is a text-based interface that allows you to interact with your computer by typing commands.

Common terminal applications include:

| Operating System | Terminal Application |
|---|---|
| Windows | Command Prompt or PowerShell |
| macOS | Terminal |
| Linux | GNOME Terminal, Konsole, or another terminal application |

A terminal can be used to check Python versions, run Python scripts, and enter the Python interactive shell.

## 4. Code Editors and IDEs

**IDE** stands for **Integrated Development Environment**.

An IDE combines development tools such as:

- A code editor
- Testing tools
- A terminal

Popular code editors and IDEs for Python development include:

- Visual Studio Code (VS Code)
- PyCharm
- Spyder

### Setting Up VS Code for Python

1. Open your project folder in VS Code.
2. Create a Python file with the `.py` extension.
3. Install Microsoft's official Python extension through the Extensions view.

You can also install the extension through the terminal:

```bash
code --install-extension ms-python.python
```

On macOS, the `code` command must first be added to your `PATH`.

**Important:** The Python extension adds Python support to VS Code, but it does not install the Python interpreter itself.

### Selecting a Python Interpreter

A **Python interpreter** is the program that executes Python code.

To select one in VS Code:

1. Open the Command Palette.
2. Search for `Python: Select Interpreter`.
3. Select an installed Python 3 interpreter.

The selected interpreter tells VS Code which Python installation to use.

## 5. Running Python Scripts

You can run a Python script using the VS Code Run button or through the terminal.

### Running a Script Through the Terminal

Suppose your project folder is named `python-projects` and your Python file is named `main.py`.

First, navigate into the project folder:

```bash
cd python-projects
```

Then run the script:

```bash
python main.py
```

If your system uses `python3` for Python 3, run:

```bash
python3 main.py
```

**Important:** Run the command from the directory containing your Python file.

### Running a Script Using VS Code

1. Open the Python file.
2. Click the Run button, represented by a play icon in the upper-right corner.
3. VS Code opens a terminal and executes the script.

## 6. Using the Python Interactive Shell

The **Python interactive shell** allows you to enter Python commands one at a time and immediately see their results.

To start it, open a terminal and run:

```bash
python
```

Or:

```bash
python3
```

Use whichever command starts your Python 3 interpreter.

The `>>>` symbol is the Python prompt. It means the interpreter is waiting for your command.

### Example

Enter:

```python
print("Hello, world!")
```

Expected output:

```text
Hello, world!
```

### Understanding REPL

The Python interactive shell follows a process called **REPL**:

- **Read** – The interpreter reads your input.
- **Evaluate** – It evaluates or executes the command.
- **Print** – It displays the result.
- **Loop** – It returns to the prompt and waits for another command.

This process repeats as long as the interactive shell is running.

### Invalid Input

If you enter something that is not valid Python code, the interpreter displays a syntax error.

Example:

```python
something random
```

Possible error:

```text
SyntaxError: invalid syntax
```

The shell then returns to the prompt, allowing you to enter another command.

### Exiting the Interactive Shell

You can exit by typing:

```python
exit()
```

You can also use these keyboard shortcuts:

| Operating System | Shortcut |
|---|---|
| Windows | `Ctrl + Z`, then press `Enter` |
| macOS | `Ctrl + D` |
| Linux | `Ctrl + D` |

## 7. When Should You Use the Interactive Shell?

The interactive shell is useful for:

- Testing small pieces of code.
- Exploring Python commands.
- Experimenting with methods and expressions.
- Checking results without creating a separate Python file.

For longer programs or projects involving multiple files, use a code editor or IDE.

## Key Takeaways

- Download Python from the official [Python website](https://www.python.org/).
- Use `python --version` or `python3 --version` to verify the installation.
- A terminal is a text-based interface for entering commands.
- IDE means Integrated Development Environment.
- VS Code, PyCharm, and Spyder are common Python development tools.
- The Python extension adds Python support to VS Code but does not install Python itself.
- A Python interpreter executes Python code.
- Use `python main.py` or `python3 main.py` to run a script.
- The interactive shell executes commands one at a time.
- REPL means Read, Evaluate, Print, Loop.
- Use `exit()` to leave the interactive shell.

## Assignment

Review the Python installation topics and concepts covered in this lesson.