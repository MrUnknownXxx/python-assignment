# =============================================================================
# PYTHON FUNDAMENTALS - STUDY NOTES
# Questions and Answers for learning Python in VS Code
# =============================================================================
#
# HOW TO USE THIS FILE
# 1. Save this file as: python_fundamentals_notes.py
# 2. Open it in Visual Studio Code.
# 3. Every line in this file is a comment, so running it will not execute
#    the examples. This makes it a safe set of study notes.
# 4. To practise an example, copy only the code lines (remove the leading #)
#    into a separate Python file or the VS Code terminal.
#
# IMPORTANT: Python's latest stable release changes over time. The version
# recorded in Question 2 was checked on 7 December 2026.
#
# =============================================================================
# 1. WHAT IS PYTHON? WHO CREATED PYTHON?
# =============================================================================
#
# QUESTION:
# What is Python, and who created it?
#
# ANSWER:
# Python is a high-level, general-purpose programming language. It is known
# for readable syntax and is used to create websites, automation scripts,
# software, data analysis tools, AI applications, and much more.
#
# Python was created by Guido van Rossum, a Dutch programmer. He began
# developing it in the late 1980s at CWI (Centrum Wiskunde & Informatica)
# in the Netherlands. Python was designed to be easy to read and productive.
#
# Example:
# print("Hello, Python!")
#
# =============================================================================
# 2. WHEN WAS PYTHON FIRST RELEASED? WHAT IS THE CURRENT VERSION?
# =============================================================================
#
# QUESTION:
# When was the first version of Python released? What is the current version?
#
# ANSWER:
# The first publicly released version was Python 0.9.0, released in February
# 1991. The first major official 1.0 release came later, in January 1994.
#
# As checked on 7 December 2026, the latest stable Python release listed by
# python.org is Python 3.15.2.
#
# Note:
# - Python 3.15.2 is the latest stable release at the date of these notes.
# - Your computer may have an older version installed.
# - Check your installed version in the VS Code terminal with:
#
#   python --version
#   python3 --version
#
# =============================================================================
# 3. WHERE IS PYTHON USED? MAIN AREAS OF APPLICATION
# =============================================================================
#
# QUESTION:
# Where is Python being used? Tell me the areas.
#
# ANSWER:
# Python is used in many industries and fields, including:
#
# 1. Web development:
#    Building websites and web applications using frameworks such as Django
#    and Flask.
#
# 2. Artificial intelligence (AI) and machine learning:
#    Building intelligent systems and training models using tools such as
#    PyTorch, TensorFlow, and scikit-learn.
#
# 3. Data science and data analysis:
#    Cleaning, analysing, and visualising data using pandas, NumPy, and
#    Matplotlib.
#
# 4. Automation and scripting:
#    Automating repetitive tasks such as renaming files, processing documents,
#    and generating reports.
#
# 5. Scientific computing and research:
#    Performing calculations, simulations, and research.
#
# 6. Cybersecurity:
#    Writing defensive security tools, log analysers, and testing utilities.
#
# 7. Desktop applications:
#    Creating graphical applications using libraries such as Tkinter and
#    PySide.
#
# 8. Game development:
#    Creating games and prototypes using libraries such as Pygame.
#
# 9. Internet of Things (IoT) and embedded projects:
#    Working with devices and boards such as Raspberry Pi and MicroPython-
#    supported microcontrollers.
#
# 10. Cloud, DevOps, and testing:
#     Automating infrastructure, deployment tasks, and software tests.
#
# =============================================================================
# 5. WHAT IS PEP 8, AND WHY DO DEVELOPERS USE IT?
# =============================================================================
#
# QUESTION:
# What is PEP 8, and why do developers use it?
#
# ANSWER:
# PEP means Python Enhancement Proposal. PEP 8 is the official Python style
# guide. It recommends conventions for formatting and writing readable,
# consistent Python code.
#
# Developers use PEP 8 because:
# - Code becomes easier to read and understand.
# - Teams can follow a common coding style.
# - Code reviews and maintenance become easier.
# - Consistent formatting reduces unnecessary confusion.
#
# Common PEP 8 recommendations:
# - Use 4 spaces for each indentation level.
# - Use snake_case for function and variable names.
# - Keep lines reasonably short (the traditional recommendation is 79
#   characters for code).
# - Put spaces around most operators.
#
# Example:
# student_name = "Aman"
# total_marks = 450
#
# =============================================================================
# 6. WHAT IS pip, AND WHY DO WE USE IT?
# =============================================================================
#
# QUESTION:
# What is pip, and why do we use it?
#
# ANSWER:
# pip is Python's package installer. It downloads and installs third-party
# Python packages, usually from the Python Package Index (PyPI).
#
# We use pip when we need functionality that is not included in Python's
# standard library.
#
# Examples of packages:
# - requests: making HTTP requests
# - pandas: working with data
# - matplotlib: creating charts
#
# Useful terminal commands (type these in the VS Code terminal, not as
# ordinary Python statements):
#
#   python -m pip --version
#   python -m pip install requests
#   python -m pip install pandas
#   python -m pip list
#   python -m pip uninstall requests
#
# Using "python -m pip" helps ensure pip belongs to the Python interpreter
# selected for that command.
#
# =============================================================================
# 7. HIGH-LEVEL LANGUAGE VS LOW-LEVEL LANGUAGE
# =============================================================================
#
# QUESTION:
# What is the difference between high-level and low-level languages?
# Give an example of each.
#
# ANSWER:
# A high-level language uses syntax and concepts that are relatively easy for
# humans to read and write. It hides many hardware details.
#
# Examples: Python, Java, and JavaScript.
#
# A low-level language is closer to the hardware and gives more direct control
# over memory or processor operations. It is generally more hardware-specific
# or harder for beginners to read.
#
# Examples: machine code and assembly language.
#
# Example of high-level Python:
# total = 10 + 20
#
# Example of a low-level assembly-style instruction:
# MOV AX, 10
#
# Key difference:
# High-level languages prioritise programmer productivity and abstraction.
# Low-level languages offer closer control of the computer's hardware.
#
# =============================================================================
# 8. INTERPRETED LANGUAGE VS COMPILED LANGUAGE
# =============================================================================
#
# QUESTION:
# What is the difference between an interpreted language and a compiled
# language? Explain with examples.
#
# ANSWER:
# A compiled language is commonly translated by a compiler into machine code
# or another lower-level form before the program is run.
#
# Examples often taught as compiled languages: C and C++.
#
# An interpreted language is commonly run by an interpreter, which executes
# the program or an intermediate representation at runtime.
#
# Examples often taught as interpreted languages: Python and Ruby.
#
# Important clarification:
# This is a simplified distinction. Modern language implementations often
# combine compilation and interpretation. Python's standard implementation,
# CPython, compiles source code to bytecode and then executes that bytecode
# using its virtual machine.
#
# Example:
# C source code is normally compiled into a native executable before running.
# A CPython program is normally compiled to bytecode, then that bytecode is
# executed by the CPython runtime.
#
# =============================================================================
# 9. STATICALLY TYPED VS DYNAMICALLY TYPED LANGUAGES
# =============================================================================
#
# QUESTION:
# What is the difference between statically typed and dynamically typed
# languages? Explain with examples.
#
# ANSWER:
# In a statically typed language, variable types are checked before the
# program runs (typically during compilation). A variable's declared type
# generally restricts what values it can hold.
#
# Examples: Java and C.
#
# In a dynamically typed language, types are associated with values and are
# checked while the program runs. A name can be assigned values of different
# types at different times.
#
# Examples: Python and JavaScript.
#
# Python example:
# value = 100
# print(type(value))       # <class 'int'>
#
# value = "Hello"
# print(type(value))       # <class 'str'>
#
# The name "value" first refers to an integer and later refers to a string.
# Python is dynamically typed; it does not mean Python has no types.
#
# =============================================================================
# 10. STRONGLY TYPED VS WEAKLY TYPED LANGUAGES
# =============================================================================
#
# QUESTION:
# What is the difference between strongly typed and weakly typed languages?
# Explain with examples.
#
# ANSWER:
# Strong typing generally means a language does not freely mix incompatible
# types. It requires the programmer to perform a suitable conversion.
#
# Python is generally described as strongly typed.
#
# Example:
# age = 20
# message = "Age: " + str(age)   # Explicit conversion is required.
#
# The following normally raises a TypeError:
# message = "Age: " + 20
#
# Weak typing generally refers to languages that perform more implicit
# conversions between some types.
#
# JavaScript is often used as an example:
# result = "5" + 2                # JavaScript produces the string "52".
#
# Note:
# Strongly typed and weakly typed are informal terms. There is no single
# universally accepted test that divides every language into these groups.
# Do not confuse strong/weak typing with static/dynamic typing.
#
# =============================================================================
# 11. HOW DOES CPYTHON RUN A PYTHON PROGRAM FROM START TO FINISH?
# =============================================================================
#
# QUESTION:
# How does CPython run a Python program end to end?
#
# ANSWER:
# CPython is the most widely used implementation of Python. A simplified
# execution process is:
#
# 1. You write Python source code in a .py file.
# 2. CPython reads and parses the source code.
# 3. It compiles the code into Python bytecode.
# 4. Bytecode may be cached in a .pyc file inside __pycache__.
# 5. The CPython virtual machine executes the bytecode.
# 6. The program produces output or performs its requested operations.
#
# The bytecode cache is an optimisation; CPython can run a program without
# keeping a .pyc file for every source file.
#
# -------------------------------------------------------------------------
# 11(a). WHAT IS A SOURCE FILE?
# -------------------------------------------------------------------------
#
# QUESTION:
# What is a source file?
#
# ANSWER:
# A source file is the human-readable file in which a programmer writes code.
# A normal Python source file has the .py extension.
#
# Example file name:
# hello.py
#
# Example contents:
# print("Hello, World!")
#
# -------------------------------------------------------------------------
# 11(b). WHAT IS BYTECODE (.pyc FILE)?
# -------------------------------------------------------------------------
#
# QUESTION:
# What is bytecode, and what is a .pyc file?
#
# ANSWER:
# Bytecode is an intermediate, lower-level representation of Python code.
# CPython compiles source code into bytecode before executing it.
#
# A .pyc file stores cached bytecode. It is not the same as a native machine-
# code executable. It is intended for use by a compatible Python implementation
# and version.
#
# -------------------------------------------------------------------------
# 11(c). WHAT IS PVM?
# -------------------------------------------------------------------------
#
# QUESTION:
# What is PVM?
#
# ANSWER:
# PVM stands for Python Virtual Machine. It is a commonly used teaching term
# for the bytecode execution part of the Python runtime.
#
# In CPython, the interpreter evaluates bytecode instructions and carries out
# the program's operations. It is not a separate virtual computer that you
# normally install yourself.
#
# -------------------------------------------------------------------------
# 11(d). WHAT IS __pycache__?
# -------------------------------------------------------------------------
#
# QUESTION:
# What is __pycache__?
#
# ANSWER:
# __pycache__ is a folder Python commonly creates beside imported modules.
# It stores cached bytecode files, usually with names that include the Python
# implementation and version.
#
# Example folder:
# project/
#     main.py
#     __pycache__/
#         helper.cpython-315.pyc
#
# The exact file name depends on the Python version and implementation.
# Python can reuse a valid cache to avoid recompiling an unchanged module.
# You normally do not need to edit these files manually.
#
# =============================================================================
# 12. WHY DO WE SAY CPYTHON IS BOTH COMPILED AND INTERPRETED?
# =============================================================================
#
# QUESTION:
# Why do we say that CPython is a compiled as well as interpreted language?
#
# ANSWER:
# CPython uses both processes:
#
# 1. Compilation:
#    CPython compiles Python source code (.py) into bytecode.
#
# 2. Interpretation/execution:
#    The CPython runtime executes the bytecode using its evaluation engine.
#
# Therefore, in a simplified explanation, Python is often called both
# compiled and interpreted.
#
# Important:
# CPython's bytecode compilation is not the same as compiling a C program
# directly into a standalone native machine-code executable.
#
# =============================================================================
# 13. DIFFERENCES BETWEEN CPYTHON, PyPy, JYTHON, AND IRONPYTHON
# =============================================================================
#
# QUESTION:
# What are the differences among CPython, PyPy, Jython, and IronPython?
# Explain with examples.
#
# ANSWER:
#
# 1. CPython:
#    - The original and most widely used Python implementation.
#    - Written mainly in C.
#    - Uses bytecode and its runtime to execute Python programs.
#    - Has broad compatibility with Python packages, especially those with
#      C-extension support.
#    Example: Running a normal Python project using the standard Python
#    download from python.org.
#
# 2. PyPy:
#    - An alternative Python implementation.
#    - Uses a Just-In-Time (JIT) compiler to improve performance for many
#      long-running pure-Python programs.
#    - Compatibility with packages that rely on CPython-specific C extensions
#      can differ.
#    Example: Trying PyPy for a pure-Python application where execution speed
#    is important.
#
# 3. Jython:
#    - An implementation of Python designed to run on the Java platform.
#    - Integrates with Java classes and libraries.
#    - It targets the Java ecosystem; compatibility with modern CPython
#      versions and CPython C extensions is not the same.
#    Example: Using Java libraries from a Python-like program running on the
#    Java Virtual Machine (JVM).
#
# 4. IronPython:
#    - An implementation of Python for the .NET ecosystem.
#    - Integrates with .NET libraries and the Common Language Runtime (CLR).
#    - Its supported Python language version and package compatibility depend
#      on the IronPython release.
#    Example: Accessing .NET libraries from Python code in a .NET application.
#
# Quick comparison:
# CPython     -> Standard Python implementation; written mainly in C.
# PyPy        -> Alternative implementation with a JIT compiler.
# Jython      -> Python implementation for the Java platform.
# IronPython  -> Python implementation for the .NET platform.
#
# =============================================================================
# 14. WHAT ARE VARIABLES AND KEYWORDS? FIVE VARIABLE-NAMING RULES
# =============================================================================
#
# QUESTION:
# What are variables and keywords in Python? Tell me five naming rules for
# variables in Python.
#
# ANSWER:
# A variable is a name that refers to an object/value in a program.
#
# Example:
# student_name = "Riya"
# age = 15
#
# A keyword is a reserved word that has a special meaning in Python syntax.
# Examples include if, else, for, while, class, def, return, True, False,
# and None.
#
# Five variable-naming rules:
#
# 1. A name must start with a letter (A-Z or a-z) or an underscore (_).
#    Valid: name, _count
#    Invalid: 2name
#
# 2. After the first character, a name may contain letters, digits, and
#    underscores.
#    Valid: student2, total_marks
#    Invalid: total-marks
#
# 3. Spaces are not allowed in variable names.
#    Valid: first_name
#    Invalid: first name
#
# 4. Python keywords cannot be used as variable names.
#    Invalid: class = "Nine"
#
# 5. Variable names are case-sensitive.
#    age, Age, and AGE are three different names.
#
# Good practice:
# Choose meaningful names such as total_marks instead of x when the meaning
# of the value matters.
#
# =============================================================================
# 15. PYTHON'S COMMON BUILT-IN DATA TYPES
# =============================================================================
#
# QUESTION:
# What are Python's common built-in data types? Name all.
#
# ANSWER:
# Python has several built-in types. The main commonly used types are:
#
# 1. Numeric types:
#    int       -> Whole numbers, e.g. 10
#    float     -> Decimal/floating-point numbers, e.g. 10.5
#    complex   -> Complex numbers, e.g. 2 + 3j
#
# 2. Boolean type:
#    bool      -> True or False
#
# 3. Text type:
#    str       -> Text, e.g. "Python"
#
# 4. Sequence types:
#    list      -> Mutable ordered collection, e.g. [1, 2, 3]
#    tuple     -> Immutable ordered collection, e.g. (1, 2, 3)
#    range     -> Sequence of integers, e.g. range(5)
#
# 5. Mapping type:
#    dict      -> Key-value pairs, e.g. {"name": "Riya", "age": 15}
#
# 6. Set types:
#    set        -> Mutable collection of unique elements, e.g. {1, 2, 3}
#    frozenset  -> Immutable set
#
# 7. Binary types:
#    bytes        -> Immutable bytes sequence
#    bytearray    -> Mutable bytes sequence
#    memoryview   -> View of binary data without necessarily copying it
#
# 8. None type:
#    NoneType  -> The type of the special value None, used to represent
#                 the absence of a value.
#
# Example type checks:
# print(type(10))
# print(type(10.5))
# print(type("Hello"))
# print(type([1, 2, 3]))
# print(type(None))
#
# =============================================================================
# 16. PYTHON NAMING CONVENTIONS
# =============================================================================
#
# QUESTION:
# What are naming conventions? How should Python variables, functions,
# classes, and constants be named? Explain snake_case, camelCase,
# PascalCase, and UPPER_SNAKE_CASE (SCREAMING_SNAKE_CASE).
#
# ANSWER:
# Naming conventions are agreed ways of naming parts of a program. They make
# code consistent and easier to read. Python's common conventions include:
#
# 1. snake_case:
#    Words are lowercase and separated by underscores.
#    Commonly used for variables and functions.
#    Example: student_name, calculate_total()
#
# 2. camelCase:
#    The first word starts lowercase; each following word starts uppercase.
#    Example: studentName, calculateTotal()
#    This is common in some other languages, but is not the usual PEP 8
#    convention for Python functions and variables.
#
# 3. PascalCase:
#    Every word starts with an uppercase letter.
#    Commonly used for class names.
#    Example: StudentRecord, BankAccount
#
# 4. UPPER_SNAKE_CASE / SCREAMING_SNAKE_CASE:
#    All letters are uppercase and words are separated by underscores.
#    Commonly used for constants.
#    Example: MAX_SIZE, PI_VALUE
#
# Recommended Python conventions:
# - Variables: snake_case
# - Functions: snake_case
# - Classes: PascalCase
# - Constants: UPPER_SNAKE_CASE
#
# Example:
# student_name = "Riya"
# MAX_ATTEMPTS = 3
#
# def calculate_total():
#     pass
#
# class StudentRecord:
#     pass
#
# =============================================================================
# 17. DIFFERENCE BETWEEN type() AND isinstance()
# =============================================================================
#
# QUESTION:
# What is the difference between type() and isinstance()? Explain with
# examples.
#
# ANSWER:
# type(object) returns the exact type (class) of an object.
#
# isinstance(object, class_or_tuple) checks whether an object belongs to a
# class or to one of its subclasses. It is usually preferred for type checks
# when inheritance should be respected.
#
# Example:
# number = 10
#
# print(type(number) is int)       # True
# print(isinstance(number, int))   # True
#
# Inheritance example:
# class Animal:
#     pass
#
# class Dog(Animal):
#     pass
#
# pet = Dog()
#
# print(type(pet) is Animal)       # False: exact type is Dog
# print(isinstance(pet, Animal))   # True: Dog inherits from Animal
#
# Key difference:
# type() checks the exact type when compared directly.
# isinstance() also recognises instances of subclasses.
#
# =============================================================================
# 18. WHAT IS THE WALRUS OPERATOR (:=)?
# =============================================================================
#
# QUESTION:
# What is the walrus operator (:=)?
#
# ANSWER:
# The walrus operator := is called the assignment expression operator.
# It assigns a value to a variable as part of a larger expression.
#
# Example:
# if (length := len("Python")) > 5:
#     print(length)
#
# Output:
# 6
#
# Here, len("Python") is calculated, assigned to length, and then compared
# with 5 in the same expression.
#
# Use it when it makes code clearer. Do not use it merely to make a line
# shorter if that makes the code harder to understand.
#
# =============================================================================
# 19. DIFFERENCE BETWEEN == AND is OPERATORS
# =============================================================================
#
# QUESTION:
# What is the difference between == and is? Explain with examples.
#
# ANSWER:
# == is the equality operator. It checks whether two objects have equal
# values.
#
# is is the identity operator. It checks whether two references point to the
# very same object in memory.
#
# Example:
# first_list = [1, 2, 3]
# second_list = [1, 2, 3]
#
# print(first_list == second_list)  # True: values are equal
# print(first_list is second_list)  # False: separate list objects
#
# Example of identity:
# third_list = first_list
# print(first_list is third_list)   # True: both names refer to same object
#
# Common recommended use:
# if result is None:
#     print("No result")
#
# Do not use is when you mean to compare ordinary values. Use == for value
# equality and is for object identity.
#
# =============================================================================
# 20. DIFFERENCE BETWEEN / AND // IN PYTHON
# =============================================================================
#
# QUESTION:
# What is the difference between / and //? Explain with positive and
# negative examples.
#
# ANSWER:
# / is true division. It returns a floating-point result in normal numeric
# division, even when the answer is a whole number.
#
# // is floor division. It rounds the mathematical quotient down toward
# negative infinity. It does not simply remove the decimal part.
#
# Positive examples:
# print(7 / 2)    # 3.5
# print(7 // 2)   # 3
#
# Negative examples:
# print(-7 / 2)   # -3.5
# print(-7 // 2)  # -4
#
# Why is -7 // 2 equal to -4?
# The exact quotient is -3.5. Floor means moving down to the next integer,
# which is -4.
#
# Remember:
# /  -> true division
# // -> floor division
#
# =============================================================================
# 21. IMPLICIT VS EXPLICIT TYPE CONVERSION
# =============================================================================
#
# QUESTION:
# What is the difference between implicit and explicit type conversion?
# Explain with examples.
#
# ANSWER:
# Type conversion means changing a value from one data type to another.
#
# Implicit conversion:
# Python automatically converts a value in certain operations when it is
# safe and appropriate.
#
# Example:
# result = 5 + 2.5
# print(result)        # 7.5
# print(type(result))  # <class 'float'>
#
# Here, the integer 5 is promoted to a float for the calculation.
#
# Explicit conversion:
# The programmer requests a conversion using functions such as int(), float(),
# str(), or bool().
#
# Examples:
# age_text = "15"
# age_number = int(age_text)
#
# price = 25
# price_text = str(price)
#
# print(age_number)        # 15
# print(type(age_number))  # <class 'int'>
# print(price_text)        # "25"
#
# Note:
# Not every conversion is possible. For example, int("hello") raises a
# ValueError because "hello" is not a valid integer representation.
#
# =============================================================================
# 22. MEMBERSHIP, IDENTITY, LOGICAL, AND BITWISE OPERATORS
# =============================================================================
#
# QUESTION:
# What are membership, identity, logical, and bitwise operators? Tell me
# the name of all.
#
# ANSWER:
#
# 1. Membership operators:
#    in      -> True if a value is found in a sequence or collection.
#    not in  -> True if a value is not found in a sequence or collection.
#
#    Example:
#    fruits = ["apple", "mango", "banana"]
#    print("mango" in fruits)       # True
#    print("grapes" not in fruits)  # True
#
# 2. Identity operators:
#    is      -> True if two references point to the same object.
#    is not  -> True if they point to different objects.
#
#    Example:
#    a = [1, 2]
#    b = a
#    print(a is b)      # True
#    print(a is not b)  # False
#
# 3. Logical operators:
#    and  -> True when both conditions are true.
#    or   -> True when at least one condition is true.
#    not  -> Reverses the truth value.
#
#    Example:
#    age = 20
#    has_id = True
#    print(age >= 18 and has_id)  # True
#    print(age < 18 or has_id)    # True
#    print(not has_id)            # False
#
# 4. Bitwise operators:
#    &   -> Bitwise AND
#    |   -> Bitwise OR
#    ^   -> Bitwise XOR (exclusive OR)
#    ~   -> Bitwise NOT (inverts bits, using Python's integer representation)
#    <<  -> Left shift
#    >>  -> Right shift
#
#    Example:
#    a = 5       # Binary: 0101
#    b = 3       # Binary: 0011
#    print(a & b)    # 1
#    print(a | b)    # 7
#    print(a ^ b)    # 6
#    print(a << 1)   # 10
#    print(a >> 1)   # 2
#    print(~a)       # -6
#
# -------------------------------------------------------------------------
# 22(a). HOW DOES A CHAINED COMPARISON SUCH AS a < b < c WORK?
# -------------------------------------------------------------------------
#
# QUESTION:
# How does a chained comparison such as a < b < c work?
#
# ANSWER:
# Python allows multiple comparisons to be chained together.
#
# The expression:
# a < b < c
#
# means:
# a < b and b < c
#
# It also evaluates the middle expression only once. It is not exactly the
# same as writing two comparisons that independently calculate b.
#
# Example:
# a = 10
# b = 20
# c = 30
#
# print(a < b < c)  # True
#
# Another example:
# print(10 < 20 < 15)  # False, because 20 < 15 is False
#
# Chained comparisons can also use <=, >, >=, ==, and other comparison
# operators where the syntax is valid.
#
# =============================================================================
# 23. OPERATOR PRECEDENCE AND ASSOCIATIVITY IN PYTHON
# =============================================================================
#
# QUESTION:
# What are operator precedence and associativity in Python? Explain how
# they determine the order in which operators are evaluated, with examples.
#
# ANSWER:
#
# Operator precedence:
# Precedence determines which operator is evaluated first when an expression
# contains different operators and there are no parentheses changing the
# order.
#
# Example:
# result = 2 + 3 * 4
# print(result)  # 14
#
# Multiplication has higher precedence than addition, so Python calculates
# 3 * 4 first, then adds 2.
#
# Parentheses can make the intended order clear:
# result = (2 + 3) * 4
# print(result)  # 20
#
# Associativity:
# Associativity determines the grouping direction when operators have the
# same precedence.
#
# Example of left-to-right associativity:
# result = 20 - 5 - 3
# print(result)  # 12
#
# This is grouped as:
# (20 - 5) - 3
#
# Example of right-to-left associativity:
# result = 2 ** 3 ** 2
# print(result)  # 512
#
# Exponentiation is grouped from right to left:
# 2 ** (3 ** 2) = 2 ** 9 = 512
#
# A simplified precedence guide, from higher to lower:
# 1. Parentheses, indexing, attribute access, function calls
# 2. ** (exponentiation; note its interaction with unary operators)
# 3. +x, -x, ~x (unary plus, minus, and bitwise NOT)
# 4. *, @, /, //, %
# 5. +, -
# 6. <<, >>
# 7. &
# 8. ^
# 9. |
# 10. Comparisons: <, <=, >, >=, ==, !=, in, not in, is, is not
# 11. not
# 12. and
# 13. or
# 14. Conditional expression: if ... else
# 15. lambda
# 16. := (assignment expression; consult the language reference for context)
#
# Important:
# - Parentheses are the clearest way to show the intended order.
# - Comparisons can be chained, as explained in Question 22(a).
# - Some operators have special rules; the list above is a learning guide,
#   not a replacement for the official Python language reference.
#
# =============================================================================
# END OF PYTHON FUNDAMENTALS NOTES
# =============================================================================
#
# PRACTICE TIP:
# Create a separate file named practice.py and try the examples there.
# In VS Code, select the Python interpreter you want to use, then run the
# practice file using the Run Python File button or the terminal command:
#
#   python practice.py
#
