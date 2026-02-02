# CREATING CODE WITH PYTHON PROGRAMMING LANGUAGE #
''' ---------------------------------------------------------------------------------------------------------- '''

'''                                                   VS CODE:                                                  '''

# VS Code =       VS Code is a text editor. In addition to editing text, we can visually browse files
#                 and run text-based commands at a terminal.
#
#                 In the terminal, we can execute code python.py to start coding.
#
#                 In the text editor above, we can type print("hello, world"). This is a famous canonical
#                 program that nearly all coders write during their learning process.

#                 In the terminal window, we can execute commands. To run this program, we are going to need
#                 to move your cursor to the bottom of the screen, clicking in the terminal window. we can now
#                 type a second command in the terminal window. Next to the dollar sign, type python python.py
#                 and press the enter key on your keyboard.

#                 Recall that computers really only understand zeros and ones. Therefore, when you run python
#                 python.py, Python will interpret the text that you created in python.py and translate it into
#                 the zeros and ones that the computer can understand.

#                 The result of running the python python.py program is hello, world.

# Now! we just created our first program.
''' ---------------------------------------------------------------------------------------------------------- '''






''' ---------------------------------------------------------------------------------------------------------- '''

'''                                    Introduction to Python Programming Language:                           '''

#   Introduction to Python Programming Language:



#        1. Programming = Programming language is a medium to communicate with computer.


#        2. Python =      Python is a very easy and simple programming language that looks almost like English,
#                         so beginners can understand it quickly. It was created by Guido van Rossum in 1991.
#                         Python is popular because its code is clean and easy to read, and you can do many
#                         things with it, such as making websites, analyzing data, creating apps, and working
#                         with artificial intelligence. It has many built-in tools and libraries that make
#                         programming easier and faster. Overall, Python is a great language for anyone who
#                         wants to start learning programming in a simple and comfortable way.


#       3. Features of Python :-

#                          1. Easy to learn and use
#                          2. Free and open source (means it is free to use and anyone can modify it)
#                          3. Interpreted language (means code is executed line by line)
#                          4. Cross-platform compatibility
#                          5. Large standard library
#                          6. Supports multiple programming paradigms (like object-oriented, procedural, functional)
#                          7. Dynamically typed language (means you don't need to declare variable types)
#                          8. High level language (means it is closer to human language)
#                          9. Extensible and embeddable (makes it easy to integrate with other languages)
#                         10. Portable (means code can run on different platforms without modification)

''' ---------------------------------------------------------------------------------------------------------- '''






''' ---------------------------------------------------------------------------------------------------------- '''
'''                                            LECTURE 0:                                                      '''
#

''' Creating Code with Python:                                                                                 '''

#                    01. Functions

#                    02. Bugs

#                    03. Improving our First Python Program

#                    04. Data Types

#                    05. Variables

#                    06. Operators

#                    07. Type Casting

#                    08. Comments

#                    09. Pseudocode

#                    10. Further Improving Your First Python Program

#                    11. Strings and Parameters

#                    12. A small problem with quotation marks

#                    13. Formatting Strings

#                    14. More on Strings

#                    15. Integers or int

#                    16. Readability Wins

#                    17. Float Basics

#                    18. More on Floats

#                    19. Def

#                    20. Returning Values

#                    21. Returning Values From Functions  

#                    22. Facts About Print Function
 
#                    23. Mastering Strings And Printing 

#                    24. More About Numeric Types:

#                    25. Python Interactive Mode (REPL):  



'''                01. Functions:                                                                                 '''
#                                                    
# FUNCTIONS    =      Functions are verbs or actions that the computer or computer language will already know how
#                     to perform.

#                     In our python.py program, the print function knows how to print to the terminal window.

#                     The print function takes arguments. In this case, "hello, world" are the arguments that the
#                     print function takes.

 
"""   Example:   """
#                  👇 Lets, write our first python program, Create a file named Python.py and write below code in it.
#                  👇

print("Hello, World!\n")

print("I love pizza")
print("it's really good")

print("\nI love pizza,", "it's really good.\n")
''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''


'''               02. Bugs:                                                                                                                           '''

# BUGS       =       Bugs are a natural part of coding. These are mistakes, problems for you to solve! Don’t get
#                    discouraged! This is part of the process of becoming a great programmer.

#                    Imagine that in our hello.py program we accidentally typed print("hello, world",-
#                    - forgetting the final ) required by the print function. If you make this mistake, the
#                    interpreter will output an error in the terminal window!

#                    Error messages can often inform you of your mistakes and provide clues on how to fix them.
#                    However, there will be many times when the interpreter is not this helpful.

""" Example: """

# ===>               In this code, the double quotation mark at the end of the "Hello" message
#                    inside the parentheses is missing.
#                    👇
#                    👇

'''  print("Hello) '''    
''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''


'''                03. IMPROVING OUR FIRST PYTHON PROGRAM:                                                                                              '''

#                      We can personalize our first Python program.

#                      In our text editor in python.py we can add another function. input is a function that takes
#                      a prompt as an argument. We can edit our code to say.

# Example: 
input("What's your name? ")
print("hello, world\n")


#                      We can also combine both print and input functions as follows:


print("Hello!", input("What's your name? "))


#                      This edit alone, however, will not allow your program to output what your user inputs. For that, we will
#                      need to introduce us to variables
''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''


'''               04. DATA TYPES:                                                                                                                       '''


# DATA TYPES    =     Data types are the classification or categorization of data items.
#
#                     It represents the kind of value that tells what operations can be performed on
#                     a particular data.
#
#                     Every variable in Python has a specific data type.

#                     It helps Python understand how much memory to allocate and which operations are valid.


'''  COMMON DATA TYPES WHICH WE ARE USING DURING OUR PROGRAM        '''
                        
'''               4.1.  Numeric Types:	int, float, complex, None  '''

#                    1. Integer
#                    2. Float
#                    3. Complex
#                    4. None
#
#                    Numeric types deal with numbers and calculations.

#                    They are widely used in mathematical and logical operations.

'''               4.2  Text Type:	string    '''

#                     1. String
#
#                     Stores text-based information such as names, messages, commands.

'''               4.3.  Boolean Type:	bool      '''

#                     1. Boolean(bool)
#
#                     Mostly used in conditions and decision-making.

'''               4.4.  Sequence Types:         '''
#                
#                     1. Lists
#                     2. Tuple
#                     3. Range
#
#                     These store multiple values in a single variable.

'''               4.5.  Mapping Type:	          '''

#                     1. dict
#
#                     Stores data as key-value pairs.

'''               4.6.  Set Types:	          '''

#                     1. set
#                     2. frozenset
#
#                     Used for unique items and mathematical set operations.

'''             4.7.  Binary Types:	          '''

#                   1. bytes
#                   2. bytearray
#                   3. memoryview
#
#                   Used for handling binary data such as images, files, network data.


# ========================================================================================================
'''  4.1.  Numeric Types:	int, float, complex, None   '''

'''  01. INTEGER  '''
#                An integer (int) is a whole number without any decimal point.
#
#                Integers are fast for calculations because they don’t require decimal accuracy.
#
#                Commonly used in counters, loops, indexing, and math operations.

''' Example: '''

a = 5
b = 17

sum = a + b

print("Sum of", a, "and", b, "is:", sum)



'''  4.1.  Numeric Types:	int, float, complex, None   '''

'''  02. FLOAT  '''
#                A float (float) is a number that contains a decimal point.
#
#                Useful for measurements, percentages, financial calculations.
#
#                Float supports scientific notation like 1.2e3 (which means 1.2 × 1000).

''' Example: '''

a = 12.5
b = 7.3

sum = a + b

print("Sum of", a, "and", b, "is:", sum)


'''  4.1.  Numeric Types:	int, float, complex, None   '''

'''  03. COMPLEX  '''
#                A complex number has a real part and an imaginary part.
#
#                Imaginary numbers use "j" (like 3+5j).
#
#                Used heavily in engineering, physics, circuits, and signal processing.

''' Example: '''

x = 3 + 5j
y = 2 + 4j

sum = x + y

print("Sum of", x, "and", y, "is:", sum)


'''  4.1.  Numeric Types:	int, float, complex, None   '''

'''  04. NONE  '''
#                None means no value or empty value.
#
#                Used to reset variables or show “no data available”.
#
#                It is different from 0 or False — None literally means nothing.

''' Example: '''

x = None

print("The value stored in x is:", x)




# ========================================================================================================

'''  4.2.  Text Type:	string    '''

'''  01. STRING  '''
#                A string is a sequence of characters enclosed in quotes.
#
#                It can store text, sentences, symbols, and even numbers as text.
#
#                Strings are widely used for user input, messages, file handling.

''' Example: '''

name = "Sameer"
greet = "Hello"

print(greet, name)




# =======================================================================================================
'''  4.3.  Boolean Type:	bool      '''

'''  01. BOOLEAN  '''
#                Boolean stores only two values: True or False.
#
#                Works in conditions (if/else), comparisons, loops.
#
#                Helps the program make decisions.

''' Example: '''

is_student = True
is_adult = False

print("Student:", is_student)
print("Adult:", is_adult)




'''  4.4.  Sequence Types:         '''

'''  01. LIST  '''
#                A list is mutable (changeable).
#
#                append() → adds a new item at the end of the list.
#                len() → shows total number of items.
#
#                Lists are useful when data changes frequently.

''' Example: '''

fruits = ["apple", "banana", "mango"]
fruits.append("orange")       # append example

print("Fruits List:", fruits)
print("Total fruits:", len(fruits))   # len example



'''  02. TUPLE  '''
#                A tuple is immutable (unchangeable).
#
#                Faster than lists because it cannot be modified.
#
#                Used for fixed data such as coordinates, days, settings.

''' Example: '''

numbers = (10, 20, 30)

print("Tuple values:", numbers)
print("Length of tuple:", len(numbers))   # len example

            


'''                             ======================= 
-                                       type()
-                               =======================

-                  * Type is a predefined function which return the data type of the specific variable. 

'''                    
i = 5              # data type is always a class in python.
type(i)

f = 3.80
type(f)

s = "Sameer"
type(s)




'''  03. RANGE  '''
#                Range represents a sequence of numbers.
#
#                Mostly used in loops like for i in range().
#
#                It saves memory because it generates numbers only when needed.

''' Example: '''

r = range(1, 6)

print("Range values:", list(r))
print("Length of range:", len(r))    # len example




# ========================================================================================================
'''  4.5.  Mapping Type:	          '''

'''  01. DICTIONARY  '''
#                Dictionary stores key-value pairs.
#
#                Keys must be unique; values can repeat.
#
#                Used for structured data like user profiles, JSON data, settings.

''' Example: '''

student = {"name": "Sameer", "age": 20}

print("Student Dictionary:", student)
print("Total items:", len(student))    # len example




# =======================================================================================================
'''  4.6.  Set Types:	          '''

'''  01. SET  '''
#                Set stores unique items only (no duplicates).
#
#                Order is not guaranteed.
#
#                Best for removing duplicates and doing math operations like union, intersection.

''' Example: '''

unique_numbers = {1, 2, 3, 3, 4}

print("Set values:", unique_numbers)
print("Length of set:", len(unique_numbers))   # len example



'''  02. FROZENSET  '''
#                Frozenset is an immutable set.
#
#                Useful when you want a constant set of unique values.
#
#                Can be used as a dictionary key because it is immutable.

''' Example: '''

fs = frozenset([10, 20, 30])

print("Frozenset values:", fs)
print("Length of frozenset:", len(fs))    # len example




# ========================================================================================================
'''  4.7.  Binary Types:	          '''

'''  01. BYTES  '''
#                Bytes represent raw binary values (0–255).
#
#                Mostly used in files, images, audio, network data.
#
#                Immutable — cannot be changed.

''' Example: '''

b = b"Hello"

print("Bytes value:", b)
print("Length of bytes:", len(b))    # len example



'''  02. BYTEARRAY  '''
#                Bytearray is the mutable version of bytes.
#
#                Useful when you need to edit binary files or streams.
#
#                Supports update operations.

''' Example: '''

ba = bytearray([65, 66, 67])

print("Bytearray value:", ba)
print("Length of bytearray:", len(ba))   # len example



'''  03. MEMORYVIEW  '''
#                Memoryview gives direct access to bytes-like data without copying.
#
#                Useful for high-performance programming.
#
#                Saves memory when working with large binary files.

''' Example: '''

mv = memoryview(b"ABC")

print("Memoryview value:", mv)
print("Length of memoryview:", len(mv))   # len example


''' ------------------------------------------------------------------------------------- '''
# NOTE: In Python, all the below data types are actually CLASSES internally.
#       When we create values like:
#           5           → object of class 'int'
#           3.14        → object of class 'float'
#           "Sameer"    → object of class 'str'
#           True/False  → objects of class 'bool'
#           None        → object of class 'NoneType'
#
#       Meaning:
'''       -------------------------------------------------------  '''
#         EVERYTHING IN PYTHON IS AN OBJECT CREATED FROM A CLASS
'''       -------------------------------------------------------   '''
#             Even functions, modules, lists, tuples, variables — all
#             are objects in Python because Python follows:
#
#             **"Everything is an Object" philosophy**

# Detailed & correct definitions:
#
# 1. int (Integer)
#    - Stores whole numbers (positive, negative, zero).
#    - Example: 10, -3, 0
#
# 2. float (Floating Point)
#    - Stores decimal numbers.
#    - Example: 3.14, -0.99
#
# 3. str (String)
#    - Stores sequence of characters.
#    - Example: "Sameer", "123", "Python"
#
# 4. bool (Boolean)
#    - Stores True or False.
#    - Internally a subclass of int.
#    - True → 1, False → 0
#
# 5. NoneType
#    - Type of the special value None.
#    - Represents "no value", "empty", or "null".
#
'''  EXTRA IMPORTANT FACTS:  '''
# ------------------------------
# - Python automatically decides data type at runtime (Dynamic Typing).
# - Every data type is a CLASS.
# - Every value you create is an OBJECT of its class.
# - Variables do not store values directly — they reference objects.
#
# Example:
#     x = 5
#     Here:
#         - 5 is an object of class 'int'
#         - x is just a name pointing to that object


#          int is a class

#          5 is already an object of class int (Python creates it automatically)

#          x is not a box

#          x is just a label (name) pointing to the int object 5

''' 📌 Actual Internal Process (Correct Understanding)  '''

#         When we write:

# x = 5


# Internally:

#         Python creates an object of class int with value 5

#         This is like calling int(5)

#         Python stores this object in memory

#         Python makes the name x point to that object

# 📌 So the value (5) is used by the int class internally to create the object.



''' 🎯 Perfect One-Line Definition (Fully Correct)   '''

#         The int class is predefined, and when we write x = 5, Python creates an int object
#         with value 5 and makes x point to that object.

''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''







''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''


'''                05. VARIABLES:                                                                                                                        '''


# VARIABLES    =       A variable is just a container for a value within our own program.

#                      In our program, we can introduce our own variable in our program by editing it to read
  


'''  Rules for Variable Creation in Python '''


#                    1. Variable names in Python are case-sensitive, meaning name, Name and NAME are treated as different variables.

#                    2. A variable name cannot start with a number, so names like 1value are invalid but value1 is valid.

#                    3. A variable can only contain letters, digits, and underscores, and no special characters like @, $, or - are allowed.

#                    4. Spaces cannot be used inside variable names, so student_name is valid but student name is not.

#                    5. Python keywords like if, else, for, class, and def cannot be used as variable names because they have special meaning.

#                    6. It is recommended to use meaningful and descriptive variable names to make the code easier to read and understand.

#                    7. Python follows snake_case naming style, where all letters are lowercase and words are separated by underscores.
 
#                    8. Python variables are dynamically typed, which means the same variable can hold different types of values at different times.

#                    9. A variable name can start with an underscore, which usually indicates internal or private usage in code.

#                    10. A variable must always start with a letter or an underscore, and never with a digit or any special character.

''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''







''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''
'''                06. OPERATORS:                                                                                                                        '''


# OPERATORS     =    Operators are special symbols in Python that perform operations on one or more operands.

#                    They are used to perform calculations, comparisons, assignments, logical operations,
#                    and more on values or variables.


''' COMMON OPERATORS WHICH WE USE IN PYTHON   '''


'''              6.1.  Arithmetic Operators     '''

#                6.1.1 Addition (+)
#                6.1.2 Subtraction (-)  
#                6.1.3 Multiplication (*)
#                6.1.4 Division (/)
#                6.1.5 Modulus (%)       
#                6.1.6 Floor Division (//)    -> returns only whole number part
#                6.1.7 Exponent (** )         -> used for power (like 2**3 = 8)


'''              6.2.  Assignment Operators     '''

#                6.2.1  +=     (Addition Assignment)
#                      x += 5  means  x = x + 5

#                6.2.2  -=     (Subtraction Assignment)
#                      x -= 3  means  x = x - 3

#                6.2.3  *=     (Multiplication Assignment)
#                      x *= 4  means  x = x * 4

#                6.2.4  /=     (Division Assignment)
#                      x /= 2  means  x = x / 2

#                6.2.5  %=     (Modulus Assignment)
#                      x %= 3  means  x = x % 3

#                6.2.6  //=    (Floor-Division Assignment)
#                      x //= 2 means x = x // 2

#                6.2.7  **=    (Exponent Assignment)
#                      x **= 3 means x = x ** 3


'''              6.3.  Comparison Operators     '''

#                6.3.1  ==     (Equal)
#                6.3.2  !=     (Not Equal)
#                6.3.3  >      (Greater Than)
#                6.3.4  <      (Less Than)
#                6.3.5  >=     (Greater Than or Equal)
#                6.3.6  <=     (Less Than or Equal)


'''              6.4.  Logical Operators     '''

#                6.4.1  and
#                6.4.2  or
#                6.4.3  not


'''              6.5.  Bitwise Operators     '''

#                6.5.1  &    → AND
#                6.5.2  |    → OR
#                6.5.3  ^    → XOR
#                6.5.4  ~    → NOT
#                6.5.5  <<   → Left Shift
#                6.5.6  >>   → Right Shift


'''              6.6.  Membership Operators     '''

#                6.6.1  in
#                6.6.2  not in


'''              6.7.  Identity Operators     '''

#                6.7.1  is
#                6.7.2  is not


'''              6.8.  Increment/Decrement Operators     '''

#                6.8.1  x += 1
#                6.8.2  x -= 1


# ========================================================================================================

''' 6.1. Arithmetic Operators:             '''


''' 6.1.1 Addition (+)    '''

#                    Addition (+) adds two numbers or variables.
#
#                    Used when you want to sum values.
#
#                    Commonly used in calculations, counters, and totals.

''' Example: '''

a = 10
b = 5

sum = a + b

print("Sum of", a, "and", b, "is:", sum)


''' 6.1.2 Subtraction (-)    '''

#                    Subtraction (-) subtracts one number from another.
#
#                    Used when you want to find the difference between values.
#
#                    Commonly used in calculations, balances, and decreases.

''' Example: '''

a = 15
b = 7

diff = a - b

print("Difference between", a, "and", b, "is:", diff)


''' 6.1.3 Multiplication (*)    '''

#                    Multiplication (*) multiplies two numbers or variables.
#
#                    Used when you want to find the product of values.
#
#                    Commonly used in scaling, area calculations, totals.

''' Example: '''

a = 6
b = 4

product = a * b

print("Product of", a, "and", b, "is:", product)


''' 6.1.4 Division (/)    '''

#                    Division (/) divides one number by another.
#
#                    Returns a float result even if numbers divide exactly.
#
#                    Commonly used in averages, ratios, percentages.

''' Example: '''

a = 20
b = 4

quotient = a / b

print("Division of", a, "by", b, "is:", quotient)


''' 6.1.5 Modulus (%)    '''

#                    Modulus (%) gives the remainder of a division.
#
#                    Used when you want to know leftover or check even/odd numbers.
#
#                    Commonly used in loops, calculations, or cycles.

''' Example: '''

a = 17
b = 5

remainder = a % b

print("Remainder when", a, "is divided by", b, "is:", remainder)


''' 6.1.6 Floor Division (//)    '''

#                    Floor Division (//) divides two numbers and returns only the whole number part.
#
#                    Useful when you want integer results without decimals.
#
#                    Commonly used in indexing, loops, and integer calculations.

''' Example: '''

a = 17
b = 5

floor_div = a // b

print("Floor division of", a, "by", b, "is:", floor_div)


''' 6.1.7 Exponent (**)    '''

#                    Exponent (**) raises a number to the power of another number.
#
#                    Commonly used in calculations involving powers, squares, cubes.
#
#                    Example: 2**3 = 8 (2 to the power of 3)

''' Example: '''

a = 2
b = 3

power = a ** b

print(a, "raised to the power", b, "is:", power)




# ========================================================================================================

''' 6.2. Assignment Operators:             '''


''' 6.2.1 Addition Assignment (+=)    '''

#                    Adds a value to the existing variable.
#
#                    x += 5  is the same as x = x + 5
#
#                    Commonly used to increment counters or totals.

''' Example: '''

x = 10
x += 5

print("After x += 5, x is:", x)


''' 6.2.2 Subtraction Assignment (-=)    '''

#                    Subtracts a value from the existing variable.
#
#                    x -= 3  is the same as x = x - 3
#
#                    Used to decrease values, balances, or counters.

''' Example: '''

x = 10
x -= 3

print("After x -= 3, x is:", x)


''' 6.2.3 Multiplication Assignment (*=)    '''

#                    Multiplies the variable by a value.
#
#                    x *= 4  is the same as x = x * 4
#
#                    Useful for scaling or multiplying totals.

''' Example: '''

x = 5
x *= 4

print("After x *= 4, x is:", x)


''' 6.2.4 Division Assignment (/=)    '''

#                    Divides the variable by a value.
#
#                    x /= 2  is the same as x = x / 2
#
#                    Commonly used in averages, ratios, or reductions.

''' Example: '''

x = 20
x /= 2

print("After x /= 2, x is:", x)


''' 6.2.5 Modulus Assignment (%=)    '''

#                    Updates the variable with its remainder after division.
#
#                    x %= 3  is the same as x = x % 3
#
#                    Useful in cycles, looping conditions, or even/odd checks.

''' Example: '''

x = 17
x %= 3

print("After x %= 3, x is:", x)


''' 6.2.6 Floor-Division Assignment (//=)    '''

#                    Updates the variable with floor division result.
#
#                    x //= 2  is the same as x = x // 2
#
#                    Commonly used in integer division without decimals.

''' Example: '''

x = 17
x //= 2

print("After x //= 2, x is:", x)


''' 6.2.7 Exponent Assignment (**=)    '''

#                    Updates the variable with its power.
#
#                    x **= 3  is the same as x = x ** 3
#
#                    Used in power calculations or exponential growth.

''' Example: '''

x = 2
x **= 3

print("After x **= 3, x is:", x)




# ========================================================================================================
''' 6.3. Comparison Operators:             '''


''' 6.3.1 Equal (==)    '''

#                    Checks if two values are equal.
#
#                    Returns True if equal, otherwise False.
#
#                    Used in conditions, loops, and decision-making.

''' Example: '''

a = 10
b = 10

print(a, "==", b, "is:", a == b)


''' 6.3.2 Not Equal (!=)    '''

#                    Checks if two values are not equal.
#
#                    Returns True if values are different, otherwise False.
#
#                    Useful in comparisons and conditional statements.

''' Example: '''

a = 10
b = 5

print(a, "!=", b, "is:", a != b)


''' 6.3.3 Greater Than (>)    '''

#                    Checks if left value is greater than right value.
#
#                    Returns True if condition satisfies, otherwise False.

''' Example: '''

a = 15
b = 10

print(a, ">", b, "is:", a > b)


''' 6.3.4 Less Than (<)    '''

#                    Checks if left value is smaller than right value.
#
#                    Returns True if condition satisfies, otherwise False.

''' Example: '''

a = 7
b = 12

print(a, "<", b, "is:", a < b)


''' 6.3.5 Greater Than or Equal (>=)    '''

#                    Checks if left value is greater than or equal to right value.

''' Example: '''

a = 10
b = 10

print(a, ">=", b, "is:", a >= b)


''' 6.3.6 Less Than or Equal (<=)    '''

#                    Checks if left value is less than or equal to right value.

''' Example: '''

a = 5
b = 8

print(a, "<=", b, "is:", a <= b)




# ========================================================================================================


''' 6.4. Logical Operators:             '''


''' 6.4.1 and    '''

#                    Returns True if both conditions are True.
#
#                    Used in combining multiple conditions.

''' Example: '''

x = True
y = False

print("x and y is:", x and y)


''' 6.4.2 or    '''

#                    Returns True if at least one condition is True.
#
#                    Useful in multiple conditional checks.

''' Example: '''

x = True
y = False

print("x or y is:", x or y)


''' 6.4.3 not    '''

#                    Returns the opposite boolean value.
#
#                    Useful in reversing conditions.

''' Example: '''

x = True

print("not x is:", not x)




# ========================================================================================================


''' 6.5. Bitwise Operators:             '''


''' 6.5.1 AND (&)    '''

#                    Performs AND operation on bits of numbers.

''' Example: '''

a = 5   # 0101 in binary
b = 3   # 0011 in binary

print("a & b =", a & b)   # Result: 1 (0001)


''' 6.5.2 OR (|)    '''
#                    Performs OR operation on bits of numbers.

''' Example: '''

a = 5   # 0101 in binary
b = 3   # 0011 in binary

print("a | b =", a | b)   # Result: 7 (0111)


''' 6.5.3 XOR (^)    '''

#                    Performs XOR (exclusive OR) on bits.
#
#                    Returns 1 if bits are different.

''' Example: '''

a = 5   # 0101 in binary
b = 3   # 0011 in binary

print("a ^ b =", a ^ b)   # Result: 6 (0110)


''' 6.5.4 NOT (~)    '''

#                    Inverts all bits of a number.

''' Example: '''

a = 5

print("~a =", ~a)   # Result: -6 (two's complement)


''' 6.5.5 Left Shift (<<)    '''

#                    Shifts bits to the left by specified positions.
#
#                    Multiplies number by 2 for each shift.

''' Example: '''

a = 5

print("a << 1 =", a << 1)   # Result: 10


''' 6.5.6 Right Shift (>>)    '''

#                    Shifts bits to the right by specified positions.
#
#                    Divides number by 2 for each shift.

''' Example: '''

a = 10

print("a >> 1 =", a >> 1)   # Result: 5




# ========================================================================================================

''' 6.6. Membership Operators:             '''


''' 6.6.1 in    '''

#                    Checks if a value exists in a sequence (list, string, tuple).
#
#                    Returns True if found, else False.

''' Example: '''

fruits = ["apple", "banana", "mango"]

print("Is 'apple' in fruits?", 'apple' in fruits)


''' 6.6.2 not in    '''

#                    Checks if a value does NOT exist in a sequence.

''' Example: '''

fruits = ["apple", "banana", "mango"]

print("Is 'grape' not in fruits?", 'grape' not in fruits)




# ========================================================================================================
''' 6.7. Identity Operators:             '''


''' 6.7.1 is    '''

#                    Checks if two variables point to the same object in memory.
#
#                    Useful when comparing object references.

''' Example: '''

x = [1, 2, 3]
y = x

print("Does x is y?", x is y)


''' 6.7.2 is not    '''

#                    Checks if two variables do NOT point to the same object.

''' Example: '''

x = [1, 2, 3]
y = [1, 2, 3]

print("Does x is not y?", x is not y)

''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''

# NOTE: In Python, all the operators above are internally implemented as CLASSES.
#       When we perform operations like:
#           5 + 3           → Python creates objects of the addition operator class and applies it to operands.
#           True and False  → Python creates objects of the logical operator class for evaluation.
#           x += 1          → Python uses the addition assignment operator class internally.
#
#       Meaning:
#         EVERY OPERATION IN PYTHON IS HANDLED BY OBJECTS OF OPERATOR CLASSES.
#
#       Even arithmetic, assignment, comparison, logical, bitwise, membership, identity, 
#       and increment/decrement operators are internally objects and methods in Python.

''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''


'''                07. TYPE CASTING:                                                   '''


# TYPE CASTING    =  Type casting (or type conversion) is the process of converting a value from one data type to another.
#
#                    Python allows conversion between different data types using built-in functions.

#                    Some conversions are valid, while others may not be possible.
#
#                    Type casting is useful when you want to perform operations on compatible types -
#                    - or need to store data in a specific type.


''' 01. int()   - convert to integer '''

#                    Converts a value to integer type.

#                    Decimal part is truncated if converting from float.

#                    Strings containing digits can also be converted.

''' Example: '''

x = 12.7
y = int(x)          # converts float to int by removing decimal part

print("Original:", x)
print("After int():", y)

s = "50"
n = int(s)          # string to int

print("String:", s)
print("After int():", n)




# ========================================================================================================
''' 02. float() - convert to float '''

#                    Converts a value to float type.

#                    Useful when performing division or precise calculations.

''' Example: '''

a = 5
b = float(a)        # int to float

print("Original:", a)
print("After float():", b)

s = "3.14"
f = float(s)        # string to float

print("String:", s)
print("After float():", f)




# ========================================================================================================
''' 03. str()   - convert to string '''

#                    Converts a value to string.

#                    Useful for printing or concatenating text with numbers.

''' Example: '''

x = 100
s = str(x)          # int to string

print("Original:", x)
print("After str():", s)

f = 12.34
s2 = str(f)         # float to string

print("Original float:", f)
print("After str():", s2)




# ========================================================================================================
''' 04. bool()  - convert to boolean '''

#                    Converts a value to True or False.

#                    0, 0.0, "", None → False, everything else → True

''' Example: '''

x = 5
b = bool(x)

print("Original:", x)
print("After bool():", b)

y = 0
b2 = bool(y)

print("Original:", y)
print("After bool():", b2)




# ========================================================================================================
''' 05. list() - convert to list '''

#                    Converts an iterable (string, tuple, set) to a list.

#                    Useful to perform list operations like append, remove, or indexing.

''' Example: '''

s = "Sameer"
l = list(s)         # string to list of characters

print("Original string:", s)
print("After list():", l)

t = (1, 2, 3)
l2 = list(t)        # tuple to list

print("Original tuple:", t)
print("After list():", l2)




# ========================================================================================================
''' 06. tuple() - convert to tuple '''

#                    Converts an iterable (string, list, set) to a tuple.

#                    Useful for storing fixed (immutable) data.

''' Example: '''

l = [1, 2, 3, 4]
t = tuple(l)

print("Original list:", l)
print("After tuple():", t)

s = "Python"
t2 = tuple(s)       # string to tuple of characters

print("Original string:", s)
print("After tuple():", t2)




# ========================================================================================================
''' 07. set() - convert to set '''

#                    Converts an iterable to a set.

#                    Removes duplicates and stores only unique elements.

''' Example: '''

l = [1, 2, 3, 2, 1]
s = set(l)

print("Original list:", l)
print("After set():", s)

s2 = set("hello")    # string to set of unique characters

print("Original string:", "hello")
print("After set():", s2)




# ========================================================================================================
''' 08. dict() - convert to dictionary '''

#                    Converts a sequence of key-value pairs (like list of tuples) to a dictionary.

#                    Keys must be unique.

''' Example: '''

pairs = [("name", "Sameer"), ("age", 20)]
d = dict(pairs)

print("Original pairs:", pairs)
print("After dict():", d)




# ========================================================================================================
'''                                         TYPE CASTING: POSSIBILITY OF CONVERSION                    '''

# #   Common restrictions with examples:

'''  Conversions that are POSSIBLE in Python: '''

'''  01. Numeric Types:  '''

#                    int → float, str, bool

#                    float → int (truncates decimal), str, bool

#                    complex → str, bool

''' 02. Text Type:      '''

#                    str → int (if string is numeric, e.g., "10"), float (if string is decimal, e.g., "3.14"), bool


''' 03.  Boolean Type:  '''

#                    bool → int (True=1, False=0), float, str

''' 04. Sequence Types:   '''

#                    list → tuple, set

#                    tuple → list, set

#                    set → list, tuple

''' 05.  Mapping Type:   '''

#                    dict → cannot be converted to numeric or bool directly, but can use dict() for copying

''' Examples of possible conversions: '''
# 01.

a = "10"
print(int(a))        # 10 → string "10" converted to int

# 02.
b = 12.5
print(int(b))        # 12 → float converted to int (decimal truncated)

# 03.
lst = [1,2,3]
print(tuple(lst))    # (1, 2, 3) → list converted to tuple



''' Conversions that are NOT POSSIBLE in Python: '''
# 01.
#  Letters-only string → int or float

s = "Hello"

# n = int(s)      # ❌ Error: cannot convert letters-only string to int
# f = float(s)    # ❌ Error: cannot convert letters-only string to float



# 02.
#  int/float → list, tuple, set, dict directly

x = 5

# l = list(x)     # ❌ Error: cannot convert int to list directly
# t = tuple(x)    # ❌ Error: cannot convert int to tuple directly
# s2 = set(x)     # ❌ Error: cannot convert int to set directly
# d = dict(x)     # ❌ Error: cannot convert int to dict directly

# 03.
#  complex → int or float

c = 3 + 4j

# n = int(c)      # ❌ Error: cannot convert complex to int
# f = float(c)    # ❌ Error: cannot convert complex to float


# 04.
#   dict → int, float, bool, complex directly

d = {"a":1}

# n = int(d)       # ❌ Error


# 05.
#  set/frozenset → int, float, complex directly

s3 = {1,2,3}

# n = int(s3)      # ❌ Error

''' Always ensure the conversion makes sense logically before applying. '''


''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''
'''  TYPE CASTING NOTE:  '''

# NOTE: Not all data types can be converted to every other type.
#       Python allows conversions only when the conversion makes sense.
#
#       Examples of valid conversions:
#           - string "10"  → int
#           - string "3.14" → float
#
#       Examples of invalid conversions:
#           - string "Hello" → int   (letters-only string cannot be converted to number)
#           - string "abc"   → float (cannot convert letters-only string to float)
#           - int/float → list/tuple/set/dict (cannot directly convert a number to these types)
#           - complex → int or float (cannot directly convert complex numbers)
#

''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''

'''                08. COMMENTS:                                                                                                                           '''

# COMMENTS      =      Comments are special lines in a program used to explain the code, make it readable,
#                      or leave notes for yourself and others. Python ignores them during execution.
#
#                     👉 They help programmers understand code easily.

#                     👉 Actual code runs, comments do not.

#                     👉 Can be used as a to-do list or documentation inside code.

# ======================================================================================================= 
''' 01. BASIC DEFINITION '''

#                      A comment is a non-executable line that explains what a program or a block of code does.

#                      It improves readability and maintainability of code.




# ======================================================================================================= 
''' 02. SINGLE-LINE COMMENTS '''

#                    Starts with a hash (#) and continues till the end of the line.

#                    Commonly used for short explanations or notes.

''' Example: '''

# This is a single-line comment

x = 5               # assign value 5 to x




# ======================================================================================================= 
''' 03. MULTI-LINE COMMENTS '''

#                    Enclosed within triple quotes (''' ''' or """ """).

#                    Useful for explaining multiple lines of code or for documentation.

''' Example: '''
'''
This is a multi-line comment
It can span multiple lines
Used to explain blocks of code
'''


# ======================================================================================================= 
''' 04. INLINE COMMENTS '''

#                    Placed on the same line as a code statement, after the code.

#                    Explains what that particular line does.

''' Example: '''

y = 10              # assign value 10 to y

z = x + y           # sum x and y, store in z




# ======================================================================================================= 
''' 05. EXAMPLE CODE USING COMMENTS '''

#                   A simple Python program demonstrating comments.

# Take input from the user
name = input("What's your name? ")     # user enters their name

# Greet the user
print("Hello,")                        # print greeting

print(name)                            # print the name entered

print("\n")                            # print a newline for spacing

''' --------------------------------------------------------------------------------------------------  '''


print("A simple code using comments is as follows:\n")  # indicate example

# take first integer input
a = int(input("Enter first integer value: "))  # convert input to integer

# take second integer input
b = int(input("Enter second integer value: ")) # convert input to integer

# calculate sum of a and b
sum = a + b   # store the sum in variable 'sum'

# display the result
print("\nThe sum of", a, "and", b, "is:", sum)  # print the sum
''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''

'''               09. PSEUDOCODE:                                                                                                                        '''

# PSEUDOCODE     =   Pseudocode is a special type of comment used as a planning tool before writing actual code.

#                    It is like an English-like description of the steps in an algorithm.

#                    Python ignores it if written as a comment.
#
#                    👉 Helps understand what steps to perform.

#                    👉 It is not executable code.

#                    👉 Serves as a blueprint or to-do list for your program.



''' 01. BASIC DEFINITION '''

#                      Pseudocode is an informal description of a program’s logic written in simple English.

#                      It helps programmers plan before coding.
#
#                      Actual code implements these steps.


''' 02. KEY POINTS '''

#                     - Not real code, just plain text to plan program logic.

#                     - Written before writing the actual program.

#                     - Explains "what to do" (plan), not "how to do it" (implementation).

#                     - Useful for beginners or complex programs.


''' 03. EXAMPLE PSEUDOCODE '''

#                     A simple pseudocode to get user input and calculate sum.


''' Example Pseudocode Steps: '''

# Step 1: Ask the user for their name

# Step 2: Print "Hello"

# Step 3: Print the name entered by user

# Step 4: Ask the user for two integer values

# Step 5: Calculate the sum of the two integers

# Step 6: Print the sum


''' 04. PSEUDOCODE IMPLEMENTATION IN PYTHON '''

# Ask the user for their name
name = input("What's your name? ")    # user enters name

# Print greeting
print("Hello,")                        # print hello

# Print the entered name
print(name)                            # print name

# Add a newline for spacing
print("\n")                            # newline for spacing

print("A simple code using pseudocode comments is as follows:\n")  # indicate example

# Take first integer input from user
a = int(input("Enter first integer value: "))   # convert input to integer

# Take second integer input from user
b = int(input("Enter second integer value: "))  # convert input to integer

# Calculate sum of the two integers
sum = a + b    # store sum in variable 'sum'

# Display the result
print("\nThe sum of", a, "and", b, "is:", sum)  # print sum

''' ------------------------------------------------------------------------------------------------------- '''






''' -------------------------------------------------------------------------------------------------------- '''

'''                10. FURTHER IMPROVING YOUR FIRST PYTHON PROGRAM:                                          '''

# FURTHER IMPROVING YOUR FIRST PYTHON PROGRAM =  We can edit and improve our code step by step to make it more 
#                                                readable and functional.
#
#                                                👉 Helps in learning how to pass multiple arguments to functions and improve code style.


''' 01. ADDING NAME INPUT AND GREETING '''

# Ask the user for their name
name = input("What's your name? ")                # user enters their name

# Print hello and the inputted name
print("hello, " + name)                           # greeting with the name



''' 02. USING MULTIPLE ARGUMENTS WITH PRINT '''

#                                                Some functions like print() can take multiple arguments separated by commas.

#                                                This is useful when you want to print several values or messages together.

# Ask the user for their name
name = input("What's your name? ")               # user enters their name

# Print hello and the inputted name using comma
print("hello,", name)                            # greeting with the name using multiple arguments


''' 03. TERMINAL OUTPUT EXAMPLE '''

#                                               If we typed “David” as input, the output would be:

#                                               hello, David

#                                               This shows that the code successfully reads input and prints it properly.
''' -------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------- '''

'''                11. STRINGS AND PARAMETERS:                                                               '''

# STRINGS AND PARAMETERS =  A string (str) is a sequence of text in Python.
#
#                           Functions can take arguments (parameters) that influence their behavior.

#                           Example: the print() function takes arguments like 'end' to control line breaks.
#
#                          👉 Parameters are values you pass to functions to change how they work.

# ======================================================================================================= 
''' 01. BASIC STRING INPUT AND PRINT '''

# Ask the user for their name
name = input("What's your name? ")     # user enters their name

# Print hello and the inputted name
print("hello,")                        # prints greeting on one line
print(name)                            # prints the name on a new line

''' 02. USING THE 'end' PARAMETER '''

#                                      The print() function has an argument called 'end' which defaults to '\n' (newline).

#                                      This means each print statement normally prints on a new line.

# We can override 'end' to prevent a newline:
print("hello,", end="")               # overwrite default newline

print(name)                           # prints the name immediately after "hello,"

''' 03. TERMINAL OUTPUT EXAMPLE '''

#                                     If we typed “David” as input, the output would be:

#                                     hello, David

#                                     This shows that the 'end' parameter controls whether a new line is created.
''' ------------------------------------------------------------------------------------------------------ '''






''' ------------------------------------------------------------------------------------------------------ '''

'''                12. A SMALL PROBLEM WITH QUOTATION MARKS:                                               '''

# QUOTATION MARKS IN STRINGS = Adding quotation marks inside a string can cause errors if not done correctly.

#                              Example: print("hello,"friend"")  # ❌ This will cause an error

#                             👉 The interpreter gets confused because it thinks the string ends at the first inner quote.



''' 01. USING SINGLE QUOTES INSIDE DOUBLE QUOTES '''


# We can fix this by using single quotes inside double quotes:
print("hello, 'friend'")             # ✅ Output: hello, 'friend'



''' 02. USING ESCAPE CHARACTER '''

# Another approach is to use the backslash (\) to escape quotes:
print("hello, \"friend\"")           # ✅ Output: hello, "friend"

#                                   The backslash tells Python to treat the following quote as part of the string

#                                   rather than the end of the string.



''' 03. SUMMARY '''


#                                  - Double quotes can contain single quotes without escaping.

#                                  - Use backslash (\) to include quotes that match the string delimiters.

#                                  - Avoid errors by properly escaping inner quotation marks.
''' ------------------------------------------------------------------------------------------------------- '''





''' ------------------------------------------------------------------------------------------------------- '''

'''                13. FORMATTING STRINGS:                                                          '''

# FORMATTED STRINGS =  Python provides a special way to include variables inside strings
#                      called **f-strings** or formatted strings.
#
#                      This is often the cleanest and most elegant method to combine text and variables.


''' 01. USING F-STRINGS '''


# Ask the user for their name
name = input("What's your name? ")       # take input from the user

# Print greeting using formatted string
print(f"hello, {name}")                  # ✅ Output: hello, David  (if name="David")



''' 02. EXPLANATION '''


#                      - The f before the quotation marks tells Python this is a formatted string.

#                      - Inside the string, curly braces {} are used to insert variable values.

#                      - This method is cleaner than concatenation using + or other methods.

#                      - You can include multiple variables inside one f-string.


''' 03. SUMMARY '''


#                     - f-strings make combining text and variables easy and readable.

#                     - Recommended for most modern Python code when printing variables inside strings.

''' ------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''

'''                14. MORE ON STRINGS:                                                            '''

# MORE ON STRINGS  =  Users might not always provide input as expected.

#                     Python provides several **string methods** to clean and format input.
#
#         Common methods include:

#                    - strip()  → removes leading and trailing whitespace

#                    - title()  → capitalizes the first letter of each word


''' 01. REMOVING WHITESPACE '''


# Ask the user for their name
name = input("What's your name? ")       # take input from the user

# Remove whitespace from the string
name = name.strip()                       # removes spaces from left and right

# Print the output
print(f"hello, {name}")                  # ✅ whitespace removed



''' 02. CAPITALIZING FIRST LETTERS '''


# Ask the user for their name
name = input("What's your name? ")

# Remove whitespace from the string
name = name.strip()

# Capitalize the first letter of each word
name = name.title()

# Print the output
print(f"hello, {name}")                  # ✅ first letter of each word capitalized



''' 03. COMBINING METHODS '''


# Ask the user for their name
name = input("What's your name? ")

# Remove whitespace and capitalize first letters in one line
name = name.strip().title()

# Print the output
print(f"hello, {name}")                  # ✅ whitespace removed & title formatted



''' 04. ONE-LINER VERSION '''


# Ask the user for their name, remove whitespace, and capitalize first letters in a single line
name = input("What's your name? ").strip().title()

# Print the output
print(f"hello, {name}")                  # ✅ fully formatted in one line



''' 05. SUMMARY '''


#                     - strip() removes unwanted spaces

#                     - title() capitalizes first letters

#                     - Methods can be chained for cleaner code

#                     - Using f-strings with formatted strings keeps the output elegant

#                     - Users can enter names with extra spaces, and your program still outputs clean results

# Learn more about Python strings in the official str documentation.
''' ------------------------------------------------------------------------------------------------------- '''







''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''

'''                15. INTEGERS OR INT:                                                          '''

# INTEGERS OR INT =   In Python, an integer is referred to as an int.

#                     Integers are whole numbers without decimals.

#                     We can perform mathematical operations like +, -, *, /, and % (modulo) on integers.


''' 01. BASIC INTEGER OPERATIONS '''

# Declare integer variables
x = 1
y = 2

# Add x and y
z = x + y

# Print result
print(z)               # ✅ Output: 3


''' 02. USING INPUTS WITH STRINGS '''

# Ask user for input (returns string)
x = input("What's x? ")  
y = input("What's y? ")

# Add strings (concatenation, not arithmetic)
z = x + y

print(z)               # ❌ Output: 12 if x=1 and y=2 because input returns strings


''' 03. TYPE CASTING TO INTEGER '''

# Convert input from string to integer using int()
x = input("What's x? ")
y = input("What's y? ")

z = int(x) + int(y)    # cast strings to integers and add

print(z)               # ✅ Output: 3 (correct addition)


''' 04. COMBINING INPUT AND CASTING '''

# Convert input to integer immediately
x = int(input("What's x? "))
y = int(input("What's y? "))

# Add integers directly and print
print(x + y)           # ✅ Output: sum of x and y


''' 05. HOW IT WORKS '''

#                     - The inner function runs first. Here, input() is called first.
#                     - The outer function runs next. Here, int() converts input to integer.
#                     - This allows functions to be nested efficiently.

# Example:
# int(input("What's x? ")) → input() runs, then int() converts result to integer.


''' 06. MODULO OPERATOR '''

# The modulo operator (%) returns the remainder of division
a = 17
b = 5

remainder = a % b      # 17 % 5 = 2
print(remainder)       # ✅ Output: 2


''' 07. SUMMARY '''

#                     - Use int() to convert strings to integers before arithmetic
#                     - Input always returns a string, so conversion is necessary for math operations
#                     - Nested functions (like int(input())) are allowed
#                     - Modulo (%) gives the remainder after division
#                     - Python int documentation contains more info

''' ------------------------------------------------------------------------------------------------------- '''





''' ------------------------------------------------------------------------------------------------------- '''

'''                16. READABILITY WINS:                                                           '''

# READABILITY WINS =  Regardless of the approach you take for a coding task, your code must be readable.

#                     Use comments to give yourself and others clues about what your code is doing.

#                     Write code in a way that is easy to understand.


''' 01. EXAMPLE '''

# Ask for user input
name = input("What's your name? ")       # take input from user

# Print greeting
print("hello,")                          # print greeting

# Print inputted name
print(name)                              # print the name entered

# Output in terminal if name = "David"
# hello,
# David

''' ------------------------------------------------------------------------------------------------------- '''





''' ------------------------------------------------------------------------------------------------------- '''

'''                17. FLOAT BASICS:                                                             '''

# FLOAT BASICS =      Floating point values (float) are real numbers with a decimal point, e.g., 0.52.

#                     We can perform mathematical operations with floats just like integers.


''' 01. BASIC FLOAT INPUT '''

x = float(input("What's x? "))          # convert input to float
y = float(input("What's y? "))

print(x + y)                             # output sum of floats

# Example:
# x = 1.2, y = 3.4 → output = 4.6


''' 02. ROUNDING FLOATS '''

x = float(input("What's x? "))
y = float(input("What's y? "))

z = round(x + y)                         # round to nearest integer
print(z)                                 # output rounded sum


''' 03. FORMATTING LARGE NUMBERS '''

x = float(input("What's x? "))
y = float(input("What's y? "))

z = round(x + y)
print(f"{z:,}")                          # output with commas e.g., 1000 → 1,000

''' ------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------- '''

'''                18. MORE ON FLOATS:                                                           '''

# MORE ON FLOATS =    Floats can be rounded to a specific number of decimal places.

#                     Use round(number, ndigits) or formatted strings.


''' 01. DIVISION AND ROUNDING '''

x = float(input("What's x? "))
y = float(input("What's y? "))

z = x / y
print(z)                                  # output raw division

# Example:
# x = 2, y = 3 → output = 0.6666666666


''' 02. ROUNDING TO 2 DECIMAL PLACES '''

x = float(input("What's x? "))
y = float(input("What's y? "))

z = round(x / y, 2)                       # round to 2 decimal places
print(z)                                  # output rounded result


''' 03. FORMATTING USING F-STRING '''

x = float(input("What's x? "))
y = float(input("What's y? "))

z = x / y
print(f"{z:.2f}")                         # output rounded to 2 decimals using f-string

''' ------------------------------------------------------------------------------------------------------- '''




''' ------------------------------------------------------------------------------------------------------- '''

'''                19. DEF (CREATING FUNCTIONS):                                                  '''

# DEF (FUNCTIONS) =   Functions allow you to group code into reusable blocks.

#                     Defined using def keyword in Python.

#                     Functions can take parameters and return values.


''' 01. BASIC FUNCTION '''

# Example: Print user-entered value and also default set value.

# 🔹 Line 1: Define a function
def hello():
    # This function simply prints "Hello!" when called.
    print("Hello!")


# 🔹 Line 2: Take input from user
name = input("What's your name? ")
#                     The string entered by the user is stored in the variable 'name'.


# 🔹 Line 3: Call the function
hello()                                  # prints: Hello!


# 🔹 Line 4: Print the name entered by the user
print(name)

''' ------------------------------------------------------------------------------------------------------- '''

# Example: Function with a default parameter

def hello(to="World"):
    # 'to' is a parameter. Default value is "World".
    print("Hello,", to)


# Call function without providing an argument
hello()                                   # prints: Hello, World


# Take input from the user
name = input("What's your name? ")


# Call function with user input
hello(name)                               # prints: Hello, <name>


''' ------------------------------------------------------------------------------------------------------- '''

# Function inside main() example

def hello(to):
    print("Hello,", to)


def main():
    name = input("What's your name? ")
    hello(name)


main()


''' ------------------------------------------------------------------------------------------------------- '''
# 🔹 Python Execution Flow (Step by Step)

#       1. Python stores the function definitions (main, hello) in memory.

#       2. Python reaches main() and executes it.

#       3. Inside main(), Python pauses for user input and stores it in 'name'.

#       4. Calls hello(name) with the user input.

#       5. hello() executes and prints: Hello, <name>

#       6. main() finishes execution and program ends.


''' ------------------------------------------------------------------------------------------------------- '''

# Example: Reusable message using a function

def hello_msg(name, age):
    print(f"\nHello! {name}")
    print(f"You are {age} years old\n")


hello_msg("Alice", 23)
hello_msg("Bob", 24)
hello_msg("Charlie", 25)


# Example: Function with multiple arguments
def display_invoice(username, amount, due_date):
    print(f"\nHello! {username}")
    print(f"Your bill of ${amount:.2f} is due: {due_date}\n")


display_invoice("Spongebob", 100.01, "Jan-01")


''' ------------------------------------------------------------------------------------------------------- '''
'''                 RETURNING VALUES FROM FUNCTIONS:                                          '''

# return = statement used to end a function and send a result back to the caller


def add(a, b):
    return a + b


def print_add(a, b):
    print(f"\nSum of {a} + {b} = {add(a, b): ,}\n")


def main_add():
    a = int(input("\nEnter a value for a: "))
    b = int(input("Enter a value for b: "))
    print_add(a, b)


main_add()


# Square function example
def square(n):
    return n * n                        # n ** 2 also works


def print_square(a):
    print(f"\nSquare of {a} = {square(a): ,}\n")


def main_square():
    a = int(input("\nEnter a value for a: "))
    print_square(a)


main_square()


# Fullname example
def create_fullname(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last


def main_fullname():
    print(f"\nYour full name is: {create_fullname('sameer', 'sharma')}\n")


main_fullname()


''' ------------------------------------------------------------------------------------------------------- '''
'''                 FUNCTION PARAMETERS AND DEFAULT VALUES                                                 '''

# Basic function with parameters
def hello(to):
    print("Hello,", to)


name = input("What's your name? ")
hello(name)


# Function with default parameter
def hello_default(to="World"):
    print("Hello,", to)


name = input("What's your name? ")
hello_default(name)                      # user input
hello_default()                          # default value


# Function inside main using parameters
def hello_main(to="World"):
    print("Hello,", to)


def main_hello():
    name = input("What's your name? ")
    hello_main(name)
    hello_main()                          # default


main_hello()


''' ------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------- '''

'''                20. RETURNING VALUES FROM FUNCTIONS:                                          '''

# RETURNING VALUES =
#       Functions can return a value back to the caller using return statement.
#       This allows passing results back for further use.

''' 01. EXAMPLE: SQUARE FUNCTION '''

def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))  # call function and print returned value


def square(n):
    return n * n                        # return square of n


# Call main function
main()

# Explanation:
#       - x is passed to square()
#       - square() calculates n*n and returns the result
#       - main() receives returned value and prints it


''' ------------------------------------------------------------------------------------------------------- '''






''' ------------------------------------------------------------------------------------------------------- '''

'''                21. RETURNING VALUES FROM FUNCTIONS:                                          '''

# RETURNING VALUES =  Functions can return a value back to the caller using return statement.

#                     This allows passing results back for further use.


''' 01. EXAMPLE: SQUARE FUNCTION '''

def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))             # call function and print returned value


def square(n):
    return n * n                                 # return square of n


# Call main function
main()


# Explanation:
#                     - x is passed to square()
#                     - square() calculates n*n and returns the result
#                     - main() receives returned value and prints it

''' ------------------------------------------------------------------------------------------------------- '''





''' ----------------------------------------------------------------------------------------------------- '''

'''                         22. FACTS ABOUT PRINT FUNCTION:                                               '''

# FACTS ABOUT PRINT FUNCTION =  The print() function does not only print a message.

#                               It can take multiple arguments (objects) and has several optional settings like sep, end, file, and flush.
#👉 In simple words:
#                               print() is not just for displaying text; it is a full-featured function that controls how output appears.


# Syntax example:
print(*objects, sep=' ', end='\n', file=None, flush=False)


''' ⭐ print() Function — Full Explanation of All Arguments  '''

#                             print() can handle multiple objects and optional arguments to control output.

#                             Let’s break each argument down one by one.


''' 01. *objects => Values to print '''

# Example:
print("Hello", 10, True)

#                          Python prints all objects in one line.

#                          ✔ Why the star (*)?
#                            The * allows print() to accept unlimited objects.


''' 02. sep=' ' => Separator between objects '''

#                          * Defines what appears between objects.

#                          * Default: space ' '

# Example:
print("A", "B", "C", sep=',')        # Output: A,B,C
print("Hello", name, sep='! ')       # Output: Hello! Sameer


''' 03. end='\n' => Ending of the line '''

#                         * Defines what is printed at the end.

#                         * Default: new line '\n'

# Example:
print("Hello", end='')              # No new line
print("World")                      # Output: HelloWorld


''' 04. file=None => Output destination '''

#                       * Default: standard output (screen)

#                       * Can be redirected to a file.

# Example:
file = open("output.txt", "w")       # Open a file in write mode
print("Hello", file=file)            # Writes Hello to file instead of screen


''' 05. flush=False => Control output buffer '''

#                       * False → normal printing

#                       * True → immediately forces output

#                       * Useful for live updates / progress bars

# Example:
print("Loading...", flush=True)      # Forces immediate output


''' ⭐ FINAL SIMPLE SUMMARY (Easy to memorize)   '''

# =======================================================================================================
'''       Argument	          Meaning	              Default	               Explanation            '''
# =======================================================================================================
#        *objects	         Values to print	         —	                   Can print multiple items
#         sep	             Separator	                ' '	                   What comes between items
#         end	             Ending	                    '\n'	               What comes after printing
#         file	             Output location	        Screen	               Print to file instead
#         flush	             Force flush	            False	               Show output immediately
# =======================================================================================================


''' ⭐ One-line definition:  =>   The print() function prints multiple objects, separated by sep,
-                                  ends with end, outputs to file, and can flush '''


''' ----------------------------------------------------------------------------------------------------- '''





''' ------------------------------------------------------------------------------------------------------------------------------------------------- '''

'''                23. MASTERING STRINGS AND PRINTING:                                        '''

# STRINGS & PRINTING =  Strings in Python are sequences of text and are of type str.

#                       Variables can store strings which can then be used with print().

#                       The print() function is very flexible: it supports multiple arguments, formatting, separators, endings, files, and more.

#                       Built-in string methods like strip(), title(), capitalize(), and split() help process user input efficiently.


''' 01. BASIC INPUT AND PRINTING '''

# Ask user for name
name = input("What's your name? ")      # take input from user
print("hello, world")                   # simple print

# Assigning input to a variable
name = input("What's your name? ")      # store user input in name
print(f"hello, {name}")                 # using f-string for formatted printing

# Using multiple arguments in print()
print("hello!", name)                   # print with comma-separated arguments
print("Hello, " + name)                 # print with string concatenation

# Avoid new line using end=""
name = input("What's your name? ")
print("hello,", end="")                 # overwrite default newline
print(name)                             # prints on same line



''' 02. STRING FORMATTING AND ESCAPE CHARACTERS '''

# f-string
print(f"Hello, {name}")                 # formatted string

# Concatenation
print("Hello " + name)                  # string concatenation

# Custom separator
print("Hello", name, sep=", ")          # separator argument

# Custom ending
print("Hello", name, end="!!!\n")       # end argument

# Automatic string joining
print("Hello " "Friend")                # prints concatenated string

# Escape quotes
print("Hello \"Friend\"")               # double quotes inside double quotes
print("Hello 'Friend'")                 # single quotes inside double quotes
print('Hello "Friend"')                 # double quotes inside single quotes

# Escape characters
print("Hello, \"Friend\"")              # escaped quotes
print("Hello\nFriend")                  # newline
print("Hello\tFriend")                  # tab

# Triple-quoted string
print("""Hello
Friend""")                              # multi-line string

# Raw string
print(r"Hello\nFriend")                 # prints \n literally



''' 03. STRING METHODS FOR USER INPUT '''

# Remove leading/trailing whitespace
name = input("Enter your name: ").strip()
print("Hello", name)

# Capitalize first letter
name = name.capitalize()
print("Hello,", name)

# Capitalize first letter of each word
name = name.title()
print("Hello,", name)

# Combining strip() and title() in one line
name = input("Enter your name: ").strip().title()
print("Hello,", name)

# Splitting first and last name
first, last = name.split(" ")
print("Hello,", first)
print("Hello,", last)


''' 04. PRINT TO FILE AND FLUSH '''

# Print to a file
f = open("output.txt", "w")
print("Hello Friend", file=f)
f.close()

# Flush output immediately
print("Loading...", flush=True)

# Print multiple variables
message = "Hello"
print(message, name)

# Unpacking list
items = ["A", "B", "C"]
print(*items)


''' 05. SUMMARY '''

#                     - print() supports multiple objects: print("Hello", name)

#                     - sep='separator' controls what goes between objects

#                     - end='ending' controls what appears at the end

#                     - file=file_object prints to file instead of screen

#                     - flush=True forces immediate output

#                     - f-strings, concatenation, and format() allow string formatting

#                     - escape sequences (\n, \t, \", \') handle special characters

#                     - Triple-quoted strings and raw strings handle multi-line and literal strings

#                     - String methods strip(), title(), capitalize(), split() help process user input efficiently

''' ------------------------------------------------------------------------------------------------------- '''







''' ------------------------------------------------------------------------------------------------------- '''

'''                24. MORE ABOUT NUMERIC TYPES:                                                            '''

# NUMERIC TYPES =
#                     Python supports different types of numbers like integers and floats.
#                     Integers (int) are whole numbers like 1, 2, -5.
#                     Floats (float) are numbers with decimal points like 0.52, 3.14.
#                     👉 Helps perform arithmetic operations in programs.
#                     👉 Python provides operators like +, -, *, /, % for calculations.


''' 01. INTEGER (int) '''

# Ask user for integer inputs
x = int(input("Enter first integer (x): "))       # convert input to integer
y = int(input("Enter second integer (y): "))      # convert input to integer

# Perform arithmetic operations
addition = x + y
subtraction = x - y
multiplication = x * y
division = x / y
modulo = x % y

# Display results
print(f"\nAddition: {x} + {y} = {addition}")
print(f"Subtraction: {x} - {y} = {subtraction}")
print(f"Multiplication: {x} * {y} = {multiplication}")
print(f"Division: {x} / {y} = {division}")
print(f"Modulo: {x} % {y} = {modulo}")

print("\n")    # extra space for readability


''' 02. FLOAT (float) '''

# Ask user for float inputs
x = float(input("Enter first float (x): "))       # convert input to float
y = float(input("Enter second float (y): "))      # convert input to float

# Simple addition
sum_result = x + y
print(f"\nSum of {x} and {y} = {sum_result}")

# Rounded sum
rounded_sum = round(sum_result)
print(f"Rounded sum = {rounded_sum}")

# Formatted sum with commas
print(f"Formatted sum = {rounded_sum:,}")

# Division
division_result = x / y
print(f"Division {x} / {y} = {division_result}")

# Division rounded to 2 decimal places
rounded_division = round(division_result, 2)
print(f"Rounded division (2 decimals) = {rounded_division}")

# Using f-string to display 2 decimal places
print(f"Formatted division = {x} / {y} = {division_result:.2f}")


''' 03. EXTRA EXAMPLES FOR DECIMAL CONTROL '''

# Method 1: Using round()
x = float(input("Enter x for division: "))
y = float(input("Enter y for division: "))
z = round(x / y, 2)
print(f"Division of {x} / {y} = {z}")


# Method 2: Using f-string formatting
x = float(input("Enter x for division: "))
y = float(input("Enter y for division: "))
z = x / y
print(f"Division of {x} / {y} = {z:.2f}")
''' ------------------------------------------------------------------------------------------------------- '''




''' ------------------------------------------------------------------------------------------------------- '''

'''                     25. PYTHON INTERACTIVE MODE (REPL):                                                  '''

# PYTHON INTERACTIVE MODE = Interactive mode is a way to run Python commands immediately as you type them.

#                           It behaves like a calculator: expressions are evaluated instantly, and results are shown immediately.

#                          👉 Useful for testing ideas quickly without writing a full program.

#                          👉 Also called REPL → Read-Evaluate-Print Loop.


''' 01. ACTIVATING INTERACTIVE MODE '''

# To start Python interactive mode:

#       - Open terminal or command prompt

#       - Type `python` and press Enter

#       - We will see >>> prompt

# Example:
# terminal> python
# >>>


''' 02. USING PYTHON AS A CALCULATOR '''

# Once in interactive mode, you can type arithmetic expressions directly:

# Addition
# >>> 2 + 3
# 5

# Multiplication
# >>> 10 * 4
# 40

# Division
# >>> 15 / 3
# 5.0

# Subtraction
# >>> 20 - 7
# 13

# Modulo (remainder)
# >>> 17 % 5
# 2

# Exponentiation
# >>> 2 ** 3
# 8


''' 03. SUMMARY '''

#                     - Interactive mode is quick for testing code.
#                     - Shows immediate results.
#                     - Works like a simple calculator.
#                     - Can explore Python features without creating a file first.

''' ------------------------------------------------------------------------------------------------------- '''





''' ------------------------------------------------------------------------------------------------------- '''
'''                                  Assignment - Lecture 0                                               '''


''' 01. Python Program: Print Twinkle Twinkle Little Star  '''

''' 02. Use the REPL and print the table of 5. '''


''' ------------------------------------------------------------------------------------------------------- '''
#            01. Functions
''' Very Easy '''
#       1. Define a function greet() that prints "Hello!".
#       2. Create a function square(x) that returns x squared.
#       3. Write a function that prints your name.
#       4. Define add(a, b) function that returns sum.
#       5. Write is_even(n) returning True if n is even.

''' Easy '''
#       6. Create greet_user(name) that greets by name.
#       7. Function cube(n) returning n^3.
#       8. Function to print numbers 1–5.
#       9. Function with default parameter: def greet(to="World").
#       10. Function to return full name from first and last names.

''' Intermediate '''
#       11. Function to print multiplication table of a number.
#       12. Function to check if a number is prime.
#       13. Function returning sum of list using for loop.
#       14. Function accepting *args and printing all values.
#       15. Function that reverses a string.

''' Tough '''
#       16. Recursive factorial function.
#       17. Recursive Fibonacci function.
#       18. Function to calculate GCD of two numbers.
#       19. Function to format names using .title() and .strip().
#       20. Function that reads numbers, converts to float, sums them.

''' ------------------------------------------------------------------------------------------------------- '''
#            02. Bugs
''' Very Easy '''
#       1. Fix syntax error: print("Hello)
#       2. Fix code: x = input("Enter x: ") print(x)
#       3. Fix: int("abc")
#       4. Fix: print(2 + "2")
#       5. Fix: name = input("Name: )

''' Easy '''
#       6. Fix indentation error in a function.
#       7. Correct if block missing colon.
#       8. Fix for i in range(5) print(i)
#       9. Correct float input with int() conversion.
#       10. Fix variable not defined error.

''' Intermediate '''
#       11. Debug summing numbers logic.
#       12. Debug reversing string function.
#       13. Fix list index error.
#       14. Handle division by zero.
#       15. Debug TypeError with type casting.

''' Tough '''
#       16. Debug recursion factorial error.
#       17. Fix swapping variables without temp.
#       18. Fix f-string formatting bug.
#       19. Debug ValueError on int conversion.
#       20. Fix logical operator misuse in conditions.

''' ------------------------------------------------------------------------------------------------------- '''
#            03. Improving Our First Python Program
''' Very Easy '''
#       1. Take name input and print with .title().
#       2. Take two numbers, sum and print using f-string.
#       3. Correct spacing using .strip().
#       4. Two numbers, print rounded sum using round().
#       5. Improve greeting with proper capitalization.

''' Easy '''
#       6. Input first & last name, combine using +.
#       7. Input age, print "You are x years old".
#       8. Function to print formatted user details.
#       9. Print sum of numbers using f-string.
#       10. Combine multiple input processing with strip & title.

''' Intermediate '''
#       11–15: Use loops for printing numbers and sum.
#       16–20: Use conditions to check number properties.

''' ------------------------------------------------------------------------------------------------------- '''
#            04. Data Types
''' 4.1 Numeric Types: int, float, complex, None '''
#       1. Input two integers, sum them.
#       2. Input two floats, print rounded sum.
#       3. Create complex number, print real & imaginary.
#       4. Assign None, check type.
#       5. Boolean check if number positive.

''' 4.2 Text Type: string '''
#       6. Input name, print length using len().
#       7. Concatenate first & last names.
#       8. Use .capitalize() and print.
#       9. Use .title() on full name.
#       10. Use .strip() to clean input.

''' 4.3 Boolean Type: bool '''
#       11. Check if number is positive.
#       12. Check if two numbers are equal.
#       13–15: Boolean expressions with and/or/not.
#       16–20: Use boolean in loops and conditionals.

''' 4.4 Sequence Types: list, tuple, range '''
#       1. Create list, append an item.
#       2. Access list element by index.
#       3. Slice a list.
#       4. Tuple creation and indexing.
#       5. Range() to generate numbers.
#       6–20: Combine list, tuple, range operations, sum(), loops.

''' 4.5 Mapping Type: dict '''
#       1. Create dict, print keys & values.
#       2. Update a value.
#       3–20: Loop through dict, print key:value, formatting.

''' 4.6 Set Types: set, frozenset '''
#       1. Create set, add an element.
#       2. Remove element.
#       3–20: Union, intersection, difference, numeric operations.

''' 4.7 Binary Types: bytes, bytearray, memoryview '''
#       1–20: Create bytes/bytearray, indexing, loops, print values.

''' ------------------------------------------------------------------------------------------------------- '''
#            05. Variables
''' Very Easy '''
#       1. Assign values, print them.
#       2. Update values using =.
#       3. Multiple assignments.
#       4. Swap variables.
#       5. Descriptive names.

''' Easy '''
#       6–10: Combine arithmetic and type casting in assignments.

''' Intermediate '''
#       11–15: Use variables in functions and loops.

''' Tough '''
#       16–20: Use variables with complex expressions, round(), int(), float().

''' ------------------------------------------------------------------------------------------------------- '''
#            06. Operators
''' 6.1 Arithmetic Operators '''
#       1. Addition (+)
#       2. Subtraction (-)
#       3. Multiplication (*)
#       4. Division (/)
#       5. Modulus (%)
#       6. Floor Division (//)
#       7. Exponent (**)

''' 6.2 Assignment Operators '''
#       1. +=
#       2. -=
#       3. *=
#       4. /=
#       5. %=
#       6. //=
#       7. **=

''' 6.3 Comparison Operators '''
#       1. ==
#       2. !=
#       3. >
#       4. <
#       5. >=
#       6. <=

''' 6.4 Logical Operators '''
#       1. and
#       2. or
#       3. not

''' 6.5 Bitwise Operators '''
#       1. &
#       2. |
#       3. ^
#       4. ~
#       5. <<
#       6. >>

''' 6.6 Membership Operators '''
#       1. in
#       2. not in

''' 6.7 Identity Operators '''
#       1. is
#       2. is not


''' 6.8 Increment/Decrement Operators '''
#       1. x += 1
#       2. x -= 1

''' ------------------------------------------------------------------------------------------------------- '''
#            07. Type Casting
#       1–20: int(), float(), str(), bool(), round(), input(), arithmetic.

''' ------------------------------------------------------------------------------------------------------- '''
#            08. Comments
#       1–20: Single-line (#), multi-line (''' ''') comments, explain code.

''' ------------------------------------------------------------------------------------------------------- '''
#            09. Pseudocode
#       1–20: Write pseudocode for addition, loops, conditions, functions.

''' ------------------------------------------------------------------------------------------------------- '''
#            10. Further Improving Your First Python Program
#       1–20: Combine input, type casting, arithmetic, functions, loops, formatting.

''' ------------------------------------------------------------------------------------------------------- '''
#            11. Strings and Parameters
#       1–20: Input strings, f-strings, concatenation, strip(), title(), capitalize(), split(), join().

''' ------------------------------------------------------------------------------------------------------- '''
#            12. A Small Problem With Quotation Marks
#       1–20: Single, double, triple quotes, escape characters, raw strings, print().

''' ------------------------------------------------------------------------------------------------------- '''
#            13. Formatting Strings
#       1–20: f-strings, format(), %, padding, alignment, concatenation.

''' ------------------------------------------------------------------------------------------------------- '''
#            14. More on Strings
#       1–20: Indexing, slicing, .find(), .replace(), .split(), .join(), loops over strings.

''' ------------------------------------------------------------------------------------------------------- '''
#            15. Integers or int
#       1–20: Arithmetic, input(), int(), nested functions, modulo (%), floor division (//), round().

''' ------------------------------------------------------------------------------------------------------- '''
#            16. Readability Wins
#       1–20: Indentation, comments, naming conventions, function decomposition, clarity.

''' ------------------------------------------------------------------------------------------------------- '''
#            17. Float Basics
#       1–20: Input float, sum, division, round(), formatted printing, f-strings.

''' ------------------------------------------------------------------------------------------------------- '''
#            18. More on Floats
#       1–20: Round division, format floats, arithmetic, nested functions.

''' ------------------------------------------------------------------------------------------------------- '''
#            19. Def
#       1–20: Function creation, parameters, default values, return values, recursion.

''' ------------------------------------------------------------------------------------------------------- '''
#            20. Returning Values
#       1–20: Return values from functions, use in expressions, sum(), square(), full name.

''' ------------------------------------------------------------------------------------------------------- '''
#            21. Returning Values From Functions
#       1–20: Use return, capture values, call functions, process numbers and strings.

''' ------------------------------------------------------------------------------------------------------- '''
#            22. Facts About Print Function
#       1–20: print() with sep, end, file, flush, multiple objects, f-strings, formatting.

''' ------------------------------------------------------------------------------------------------------- '''
#            23. Mastering Strings And Printing

#       1–20: Input strings, f-strings, concatenation, escape characters, multi-line, raw strings, strip(), 
#             title(), capitalize(), split(), join(), unpacking lists.

''' ------------------------------------------------------------------------------------------------------- '''
#            24. More About Numeric Types
#       1–20: Integers, floats, division, modulo, arithmetic, round(), f-strings, type casting.

''' ------------------------------------------------------------------------------------------------------- '''
#            25. Python Interactive Mode (REPL)
#       1–20: Practice Python as calculator, arithmetic operations, modulo, exponent, interactive testing, immediate feedback.

''' ------------------------------------------------------------------------------------------------------- '''

'''                                                END                                                      '''

''' ---------------------------------------------------------------------------------------------------------- '''







''' ---------------------------------------------------------------------------------------------------------- '''
'''             Lecture 01                                                                                   '''
#                    1. Conditionals
#                    2. if Statements
#                    3. Control Flow, elif, and else
#                    4. or
#                    5. and
#                    6. Modulo
#                    7. Creating Our Own Parity Function
#                    8. Pythonic
#                    9. match
#                   10. Summing Up
''' ---------------------------------------------------------------------------------------------------------- '''


''' --------------------------------------------------------------------------------------------------------------------------------- '''
# Conditionals = It's allow us, the programmer, to allow your program to make decisions: As if
#                our program has the choice between taking the left-hand road or the right-hand
#                road based upon certain conditions. Conditionals allow your program to make decisions,
#                choosing one path over another depending on specified conditions. Built within Python
#                are a set of “operators” that are used to ask mathematical questions.

'''  > and < '''     # symbols are probably quite familiar to us.
'''  >= denotes '''  # “greater than or equal to.”
'''  <= denotes '''  # “less than or equal to.”
'''  == denotes '''  # “equals.” Note the double equal sign: a single equal sign assigns a value, whereas two equal signs compare values.
'''  != denotes '''  # “not equal to.”
# Conditional statements compare a left-hand term to a right-hand term.

'''                                        Control Flow, elif, and else                                                  '''
''' ------------------------------------------------------------------------------------------------------------------ '''
'''                                ✅ Definition of if Statement (Simple If Condition) '''
''' ------------------------------------------------------------------------------------------------------------------ '''

#                                           1.  “If” statement is used when we want to check only one condition.
#                                           2.  If the condition is true, the block of code runs.
#                                           3.  If the condition is false, Python simply skips that block and moves ahead.

#                ✔ Meaning:
'''
-                      Python checks only one condition → a > b

-                      If TRUE → print message

-                      If FALSE → do nothing
----------------------------------------------------------------------------------------------------------------------------------------

'''

x = int(input("\nWhat's x? "))
y = int(input("What's   y? "))

if (x > y):
    print("\nx is greater than y\n")

if (x < y):
    print("\nx is less than y\n")

if (x == y):
    print("\nx is equal to y\n")

'''
┌────────────────────────┐
│         START          │
└─────────────┬──────────┘
-             │
-             ▼
┌────────────────────────┐
│   Input A, Input B     │
└─────────────┬──────────┘
-             │
-             ▼
┌───────────────────────────────────────────┐
│           Condition 1: A > B ?            │
└───────┬────────┬─────────────────┬────────┘
-       │YES                       │NO
-       ▼                          ▼
┌────────────────┐      ┌─────────────────────┐
│ Print "A > B"  │      │  Go to Condition 2  │
└───────┬────────┘      └──────────┬──────────┘
-       │                          │
-       ▼                          ▼
-                        ┌───────────────────────────────────────────┐
-                        │          Condition 2: A < B ?             │
-                        └───────┬────────┬─────────────────┬────────┘
-                                │YES                       │NO
-                                ▼                          ▼
-                       ┌────────────────┐        ┌─────────────────────┐
-                       │ Print "A < B"  │        │  Go to Condition 3  │
-                       └───────┬────────┘        └──────────┬──────────┘
-                            │                               │
-                            ▼                               ▼
-                                            ┌───────────────────────────────────────────┐
-                                            │           Condition 3: A == B ?           │
-                                            └───────┬────────┬─────────────────┬────────┘
-                                                    │YES                       │NO
-                                                    ▼                          ▼
-                                          ┌──────────────────┐          ┌──────────────────┐
-                                          │ Print "A == B"   │          │        END       │
-                                          └──────────┬───────┘          └──────────────────┘
-                                                     │
-                                                     ▼
-                                            ┌─────────────────┐
-                                            │        END      │
-                                            └─────────────────┘
----------------------------------------------------------------------------------------------------------------------------------------------
'''


''' ------------------------------------------------------------------------------------------------------------------------------------------ '''

'''                                   ✅ Definition of if-elif Statement (Multiple Conditions)                                               '''
''' ------------------------------------------------------------------------------------------------------------------------------------------ '''


#                                              1.  if-elif is used when we want to check multiple conditions one after another.
#                                              2.  Only the first TRUE condition will execute, and the rest are skipped.
#                                              3.  If all conditions are false, the chain ends without executing anything (unless else is added).


#                ✔ Meaning:
'''
-                      Check first condition → if TRUE, stop

-                      If FALSE, check next condition

-                      If FALSE again, check next condition

-                      Only one condition can execute, because elif creates a chain

---------------------------------------------------------------------------------------------------------------------------------------------------

'''
a = int(input("\nWhat's a? "))
b = int(input("What's b? "))

if a > b:
    print("A is greater")

elif a < b:
    print("A is smaller")

elif a == b:
    print("A is equal")

'''
┌────────────────────────┐
│         START          │
└─────────────┬──────────┘
-             │
-             ▼
┌────────────────────────┐
│     Input A, Input B   │
└─────────────┬──────────┘
-             │
-             ▼
┌───────────────────────────────────────────┐
│         Condition 1: A > B ?              │
└───────┬────────┬─────────────────┬────────┘
-       │bES                       │NO
-       ▼                          ▼
┌────────────────┐      ┌─────────────────────────────┐
│ Print "A > B"  │      │     Go to ELIF (A < B ?)    │
└───────┬────────┘      └──────────┬──────────────────┘
-       │                           │
-       ▼                           ▼
-                ┌───────────────────────────────────────────┐
-                │            ELIF Condition: A < B ?         │
-                └───────┬────────┬─────────────────┬────────┘
-                        │YES                       │NO
-                        ▼                          ▼
-               ┌────────────────┐        ┌─────────────────────────────┐
-               │ Print "A < B"  │        │      Go to ELIF (A == B ?)  │
-               └───────┬────────┘        └──────────┬──────────────────┘
-                       │                            │
-                       ▼                            ▼
-              ┌───────────────────────────────────────────┐
-              │            ELIF Condition: A == B ?        │
-              └───────┬────────┬─────────────────┬────────┘
-                      │YES                       │NO
-                      ▼                          ▼
-           ┌──────────────────┐          ┌──────────────────┐
-           │  Print "A == B"  │          │       END        │
-           └──────────┬───────┘          └──────────────────┘
-                      │
-                      ▼
-            ┌──────────────────┐
-            │       END        │
-            └──────────────────┘

----------------------------------------------------------------------------------------------------------------------------------------------
'''


''' ------------------------------------------------------------------------------------------------------------------------------------------ '''
'''                                       ✅ Definition of if-elif-else Statement                                                              '''
''' ------------------------------------------------------------------------------------------------------------------------------------------ '''


#                                              1.  if-elif-else is used when we want to check multiple conditions one after another.
#                                              2.  Only the first TRUE condition will execute, and the rest are skipped.
#                                              3.  If all conditions are false, the else block executes automatically.


#                ✔ Meaning:
'''
-                      Check first condition → if TRUE, stop

-                      If FALSE, check next condition

-                      If FALSE again, execute ELSE block

-                      Only one block can execute, because elif creates a chain

---------------------------------------------------------------------------------------------------------------------------------------------------

'''
a = int(input("\nWhat's a? "))
b = int(input("What's b? "))

if a > b:
    print("A is greater")

elif a < b:
    print("A is smaller")

else:
    print("A is equal")

'''
┌────────────────────────┐
│         START          │
└─────────────┬──────────┘
-             │
-             ▼
┌────────────────────────┐
│     Input A, Input B   │
└─────────────┬──────────┘
-             │
-             ▼
┌───────────────────────────────────────────┐
│         Condition 1: A > B ?              │
└───────┬────────┬─────────────────┬────────┘
-       │YES                       │NO
-       ▼                          ▼
┌────────────────┐      ┌─────────────────────────────┐
│ Print "A > B"  │      │     Go to ELIF (A < B ?)    │
└───────┬────────┘      └──────────┬──────────────────┘
-       │                           │
-       ▼                           ▼
-                ┌───────────────────────────────────────────┐
-                │            ELIF Condition: A < B ?         │
-                └───────┬────────┬─────────────────┬────────┘
-                        │YES                       │NO
-                        ▼                          ▼
-               ┌────────────────┐        ┌─────────────────────────────┐
-               │ Print "A < B"  │        │           ELSE Block         │
-               └───────┬────────┘        └──────────┬──────────────────┘
-                       │                            │
-                       ▼                            ▼
-              ┌───────────────────────────┐       ┌──────────────────┐
-              │           END             │       │  Print "A == B"  │
-              └───────────────────────────┘       └──────────┬───────┘
-                                                      │
-                                                      ▼
-                                            ┌──────────────────┐
-                                            │       END        │
-                                            └──────────────────┘

----------------------------------------------------------------------------------------------------------------------------------------------
'''


''' ------------------------------------------------------------------------------------------------------------------------------------------ '''

'''                                 ✅ Definition of if-else Statement (Two Conditions) '''
''' ------------------------------------------------------------------------------------------------------------------------------------------ '''


#                                              1.  if-else is used when we want to check a single condition and its opposite.
#                                              2.  The if block executes if the condition is True.
#                                              3.  The else block executes if the condition is False (opposite of if).


#                ✔ Meaning:
'''
-                      Check condition → if TRUE, execute IF block

-                      If FALSE, execute ELSE block

-                      Only one block executes, either IF or ELSE

---------------------------------------------------------------------------------------------------------------------------------------------------

'''

# =================================================================================================================
'''                                              OR  ==> (or)                                                   '''
''' ----------------------------------------------------------------------------------------------------------- '''

#                                   [or] allows your program to decide between one or more
#                                   alternatives.For example, we could further edit our program
#                                   as follows:
# ==================================================================================================================


x = int(input("\nWhat's x? "))
y = int(input("What's y? "))

if x > y or x < y:
    print("X is not equal to Y")

else:
    print("X is equal to Y")

'''
┌────────────────────────┐
│         START          │
└─────────────┬──────────┘
-             │
-             ▼
┌────────────────────────┐
│     Input X, Input Y   │
└─────────────┬──────────┘
-             │
-             ▼
┌─────────────────────────────────────────────┐
│ Condition: X > Y OR X < Y ?                 │
└───────────────┬───────────────┬────────────┘
-               │YES            │NO
-               ▼               ▼
┌─────────────────────────┐   ┌────────────────────┐
│ Print "X is not equal Y"│   │ Print "X is equal Y"│
└───────────────┬─────────┘   └───────────┬────────┘
-               │                         │
-               ▼                         ▼
-          ┌────────────┐           ┌────────────┐
-          │    END     │           │    END     │
-          └────────────┘           └────────────┘

----------------------------------------------------------------------------------------------------------------------------------------------
'''

'''===> '''     # Notice that the result of our program is the same, but the complexity is decreased.
#                 The efficiency of our code is increased.

'''===> '''     # At this point, our code is pretty great. However, could the design be further improved?
#                 We could further edit our code as follows:


''' ------------------------------------------------------------------------------------------------------------------------------------------

-                                   ✅ Definition of "!=" (Not Equal) with if-else
    ------------------------------------------------------------------------------------------------------------------------------------------ '''


#                                              1.  "!=" means NOT EQUAL.
#                                              2.  The if block runs when x and y have different values.
#                                              3.  The else block runs only when both are exactly equal.


#                ✔ Meaning:
'''
-                      Check condition → Is X NOT equal to Y?

-                      If TRUE → both numbers are different → print "X is not equal to Y"

-                      If FALSE → both numbers are same → print "X is equal to Y"

-                      Only one block executes (IF or ELSE)

---------------------------------------------------------------------------------------------------------------------------------------------------
'''

x = int(input("\nWhat's x? "))
y = int(input("What's y? "))

if x != y:
    print("X is not equal to Y")
else:
    print("X is equal to Y")


'''
┌────────────────────────┐
│         START          │
└─────────────┬──────────┘
-             │
-             ▼
┌────────────────────────┐
│     Input X, Input Y   │
└─────────────┬──────────┘
-             │
-             ▼
┌──────────────────────────────────────────────┐
│           Condition: X != Y ?                │
└───────────────┬───────────────┬──────────────┘
-               │YES            │NO
-               ▼               ▼
┌────────────────────────────┐   ┌──────────────────────────┐
│ Print "X is not equal to Y"│   │   Print "X is equal to Y"│
└───────────────┬────────────┘   └───────────┬──────────────┘
-               │                            │
-               ▼                            ▼
-         ┌────────────┐               ┌────────────┐
-         │    END     │               │    END     │
-         └────────────┘               └────────────┘

-----------------------------------------------------------------------------------------------------------
'''

'''===> '''     # Notice how we removed the or entirely and simply asked, “Is x not equal to y?”
#                 We ask one and only one question. Very efficient!

'''===> '''     # For the purpose of illustration, we could also change our code as follows:

''' ----------------------------------------------------------------------------------------------------------- '''

x = int(input("What's x? "))
y = int(input("What's y? "))

if x == y:
    print("x is equal to y")
else:
    print("x is not equal to y")

''' ----------------------------------------------------------------------------------------------------------- '''

#                 Notice that the == operator evaluates if what is on the left and right are equal to one another.
#                 The use of double equal signs is very important. If you use only one equal sign, an error will likely
#                 be thrown by the interpreter.

#                 Our code can be illustrated as follows:
''' ----------------------------------------------------------------------------------------------------------- '''


# ==========================================================================================================
'''                                            AND ==>  and                                                '''
''' ------------------------------------------------------------------------------------------------------ '''

#                                     Similar to or, and can be used within conditional statements.

#                                     Execute in the terminal window code grade.py. Start your new program as
#                                     follows:
# ==========================================================================================================


score = int(input("Score: "))

if score >= 90 and score <= 100:
    print("Grade: A")

elif score >= 80 and score < 90:
    print("Grade: B")

elif score >= 70 and score < 80:
    print("Grade: C")

elif score >= 60 and score < 70:
    print("Grade: D")

else:
    print("Grade: F")

''' ------------------------------------------------------------------------------------------------------ '''

#              Notice that by executing python grade.py, you will be able to input a score and get a grade.
#              However, notice how there is potential for bugs.

#             Typically, we do not want to ever trust our users to input the correct information.
#             We could improve our code as follows:
''' ------------------------------------------------------------------------------------------------------ '''


score = int(input("Score: "))

if 90 <= score <= 100:
    print("Grade: A")

elif 80 <= score < 90:
      print("Grade: B")

elif 70 <= score < 80:
      print("Grade: C")

elif 60 <= score < 70:
      print("Grade: D")

else:
      print("Grade: F")

''' ------------------------------------------------------------------------------------------------------ '''

#            Notice how Python allows you to chain together the operators and conditions in a way quite
#            uncommon to other programming languages.

#           Still, we can further improve our program:
''' ------------------------------------------------------------------------------------------------------ '''

score = int(input("Score: "))

if score >= 90:
    print("Grade: A")

elif score >= 80:
    print("Grade: B")

elif score >= 70:
    print("Grade: C")

elif score >= 60:
    print("Grade: D")

else:
    print("Grade: F")

''' ------------------------------------------------------------------------------------------------------ '''

#            Notice how the program is improved by asking fewer questions. This makes our program easier to
#            read and far more maintainable in the future.

#            You can learn more in Python’s documentation on control flow.

''' ------------------------------------------------------------------------------------------------------ '''


''' ------------------------------------------------------------------------------------------------------ '''
# ======================================================================================================== #
#                                                MODULO:
# ======================================================================================================== #
''' ------------------------------------------------------------------------------------------------------ '''


#                           1.   In mathematics, parity refers to whether a number is either even or odd.

#                           2.   The modulo % operator in programming allows one to see if two numbers divide
#                                evenly or divide and have a remainder.

#                           3.  For example, 4 % 2 would result in zero, because it evenly divides. However, 3 % 2
#                               does not divide evenly and would result in a number other than zero!

#                           4.  In the terminal window, create a new program by typing code parity.py.
#                               In the text editor window, type your code as follows:


x = int(input("What's x? "))

if x % 2 == 0:
    print("Even")
else:
    print("Odd")


#                               Notice how our users can type in any number 1 or greater to see
#                               if it is even or odd.

''' ------------------------------------------------------------------------------------------------------ '''


# ==========================================================================================================
'''                                    Creating Our Own Parity Function:                                 '''
''' ------------------------------------------------------------------------------------------------------ '''

#                                   As discussed in Lecture 0, you will find it useful to create a function
#                                   of your own!

#                                   We can create our own function to check whether a number is even or odd.
#                                   Adjust your code as follows:


def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


main()

#                               Notice that our if statement is_even(x) works even though there is no operator there.
#                               This is because our function returns a bool (Boolean), True or False, back to the main
#                               function. The if statement simply evaluates whether or not is_even of x is true or false

''' ------------------------------------------------------------------------------------------------------ '''


# ==========================================================================================================
'''                                                     Pythonic:                                        '''
''' ------------------------------------------------------------------------------------------------------ '''

#                               In the programming world, there are types of programming that are calledLoo
#                               “Pythonic” in nature. That is, there are ways to program that are sometimes
#                               only seen in Python programming. Consider the following revision to our program:


def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


def is_even(n):
    return True if n % 2 == 0 else False


main()

#                                Notice that this return statement in our code is almost like a sentence in English.
#                                This is a unique way of coding only seen in Python.

#                                We can further revise our code and make it more and more readable:


def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


def is_even(n):
    return n % 2 == 0


main()

#                                   Notice that the program will evaluate what is happening within the n % 2 == 0 as either
#                                   True or False and simply return that to the main function.

''' ---------------------------------------------------------------------------------------------------------- '''


# ==========================================================================================================
'''                                                     match                                            '''
''' ------------------------------------------------------------------------------------------------------ '''

#                                    Similar to if, elif, and else statements, match statements can be used
#                                    to conditionally run code that matches certain values.

#                                    Consider the following program:
name = input("What's your name? ")

if name == "Harry":
    print("Gryffindor")

elif name == "Hermione":
    print("Gryffindor")

elif name == "Ron":
    print("Gryffindor")

elif name == "Draco":
    print("Slytherin")

else:
    print("Who?")

#                                      Notice the first three conditional statements print the same response.

#                                      We can improve this code slightly with the use of the or keyword:

name = input("What's your name? ")

if name == "Harry" or name == "Hermione" or name == "Ron":
    print("Gryffindor")

elif name == "Draco":
    print("Slytherin")

else:
    print("Who?")


#                                       Notice the number of elif statements has decreased, improving the readability
#                                       of our code.

#                                       Alternatively, we can use match statements to map names to houses.
#                                       Consider the following code:

name = input("What's your name? ")

match name:

    case "Harry":
        print("Gryffindor")

    case "Hermione":
        print("Gryffindor")

    case "Ron":
        print("Gryffindor")

    case "Draco":
        print("Slytherin")

    case _:
        print("Who?")

#                                      Notice the use of the _ symbol in the last case. This will match with any input,
#                                      resulting in similar behavior as an else statement.

#                                      A match statement compares the value following the match keyword with each of the values
#                                      following the case keywords. In the event a match is found, the respective indented code
#                                      section is executed, and the program stops the matching.

#                                      We can improve the code:


name = input("What's your name? ")

match name:

    case "Harry" | "Hermione" | "Ron":
          print("Gryffindor")

    case "Draco":
          print("Slytherin")

    case _:
          print("Who?")

#                                       Notice, the use of the single vertical bar |. Much like the or keyword,
#                                       this allows us to check for multiple values in the same case statement.


''' ---------------------------------------------------------------------------------------------------------- '''
#            Lecture 02
''' ---------------------------------------------------------------------------------------------------------- '''
#                     1. Loops
#                     2. While Loops
#                     3. For Loops
#                     4. Improving with User Input
#                     5. More About Lists
#                     6. Length
#                     7. Dictionaries
#                     8. Mario
#                     9. Summing Up
''' ---------------------------------------------------------------------------------------------------------- '''


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                  LOOPS:                                                       '''
''' ------------------------------------------------------------------------------------------------------------ '''
#    Loops:                   Loops Essentially, loops are a way to do something over and over again.

#                             Begin by typing code hello.py in the terminal window.

#                             In the text editor, begin with the following code:

print("Hello")
print("Hello")
print("Hello")

#                             Running this code by typing python hello.py, you’ll notice that the program hello three times.

#                             In developing as a programmer, you want to consider how one could improve areas of one’s code
#                             where one types the same thing over and over again. Imagine where one might want to “meow” 500 times.
#                             Would it be logical to type that same expression of print("Hello") over and over again?

#                             Loops enable you to create a block of code that executes over and over again.


i = 3

while i != 0:
    print("Hello! World")
    i -= 1

#                            1. while loop repeats a block of code again and again
#                               as long as the condition is TRUE.

#                            2. The moment the condition becomes FALSE,
#                               the loop stops.

#                            3. You usually change the variable inside the loop,
#                               otherwise the loop will never end.

'''
┌────────────────────────┐
│         START          │
└─────────────┬──────────┘
-             │
-             ▼
┌────────────────────────┐
│     i = 3              │
└─────────────┬──────────┘
-             │
-             ▼
┌──────────────────────────────────────────┐
│      Condition:  i != 0  ?               │
└───────┬──────────────┬───────────────────┘
-       │YES           │NO
-       ▼              ▼
┌────────────────┐   ┌─────────────────────┐
│ Print "Hello!" │   │        END          │
└───────┬────────┘   └─────────────────────┘
-       │
-       ▼
┌────────────────────────┐
│   i = i - 1            │
└─────────────┬──────────┘
-             │
-             ▼
      (Go back to condition)

'''


i = 1

while (i <= 3):
    print("Hello! Sameer")
    i += 1

#                                      1. The loop runs as long as the condition (i ≤ 3) is TRUE.

#                                      2. Each time the loop runs, i increases by 1.

#                                      3. When i becomes 4, the condition becomes FALSE, and the loop stops.

'''
┌────────────────────────┐
│         START          │
└─────────────┬──────────┘
-             │
-             ▼
┌────────────────────────┐
│       i = 1            │
└─────────────┬──────────┘
-             │
-             ▼
┌───────────────────────────────────────────┐
│        Condition:  i <= 3  ?              │
└───────┬───────────────┬──────────────────┘
-       │YES             │NO
-       ▼                ▼
┌────────────────────┐   ┌──────────────────┐
│ Print "Hello!"      │   │       END        │
└──────────┬──────────┘   └──────────────────┘
-          │
-          ▼
┌────────────────────────┐
│      i = i + 1          │
└─────────────┬──────────┘
-             │
-             ▼
-   (Go back to Condition)
'''


i = 0
while i < 3:
    print("meow")
    i += 1


#                                    1. Loop starts with i = 0.
#                                    2. While the condition (i < 3) is TRUE → print "meow".
#                                    3. After printing, increase i by 1.
#                                    4. When i becomes 3, the condition becomes FALSE → loop stops.

'''
┌────────────────────────┐
│         START          │
└─────────────┬──────────┘
-             │
-             ▼
┌────────────────────────┐
│         i = 0          │
└─────────────┬──────────┘
-             │
-             ▼
┌───────────────────────────────────────────┐
│          Condition:  i < 3 ?              │
└───────┬───────────────┬──────────────────┘
-       │YES            │NO
-       ▼               ▼
┌──────────────────────┐  ┌──────────────────┐
│   Print "meow"       │  │       END        │
└──────────┬───────────┘  └──────────────────┘
-          │
-          ▼
┌────────────────────────┐
│       i = i + 1         │
└─────────────┬──────────┘
-             │
-             ▼
-     (Go back to condition)

'''
''' ------------------------------------------------------------------------------------------------------------ '''


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                  FOR LOOPS                                                  '''
''' ------------------------------------------------------------------------------------------------------------ '''

#    For Loops:                A for loop is another type of loop that lets you repeat code,
#                              not by checking a condition repeatedly (like while),
#                              but by *iterating through a sequence* such as a list or a range.

#                              To best understand a for loop, let’s first talk about a list.
#                              In everyday life, we have many lists: a grocery list, a to-do list, etc.
#                              Similarly, in Python, a list can store multiple values.

#                              A for loop iterates (goes through) a list of items, one by one.

# ------------------------------------------------------------------------------------------------------------
# Example 1: For Loop With a List
# ------------------------------------------------------------------------------------------------------------

for i in [0, 1, 2]:
    print("meow")

#                              Explanation:
#                              • i starts at 0 → prints "meow"
#                              • i becomes 1 → prints "meow"
#                              • i becomes 2 → prints "meow"
#                              • Loop ends

'''
┌────────────────────────┐
│         START          │
└─────────────┬──────────┘
-             │
-             ▼
┌────────────────────────────┐
│   List = [0, 1, 2]         │
└─────────────┬──────────────┘
-             │
-             ▼
┌───────────────────────────────────────────┐
│  For each value i in [0, 1, 2] ?          │
└───────┬───────────────────────┬──────────┘
-       │YES                    │NO
-       ▼                       ▼
┌───────────────────────┐      ┌──────────────────┐
│ Print "meow"          │      │       END        │
└──────────┬────────────┘      └──────────────────┘
-          │
-         ▼
   (Go to next item in list)
'''

# ------------------------------------------------------------------------------------------------------------
# Example 2: Using range(3) Instead of a List
# ------------------------------------------------------------------------------------------------------------

for i in range(3):
    print("meow")

#                              Explanation:
#                              • range(3) returns 0, 1, 2 automatically.
#                              • Cleaner & better for large numbers like 1,000,000.

'''
┌────────────────────────┐
│         START          │
└─────────────┬──────────┘
              │
              ▼
┌────────────────────────────┐
│     range(3) → 0,1,2       │
└─────────────┬──────────────┘
              │
              ▼
┌───────────────────────────────────────────┐
│     For each value i in range(3)?         │
└───────┬───────────────────────┬──────────┘
        │YES                    │NO
        ▼                       ▼
┌──────────────────────┐       ┌──────────────────┐
│    Print "meow"      │       │       END        │
└──────────┬───────────┘       └──────────────────┘
           │
           ▼
    (Go to next i)
'''

# ------------------------------------------------------------------------------------------------------------
# Example 3: Using Underscore (_) Instead of i (when variable is not used)
# ------------------------------------------------------------------------------------------------------------

for _ in range(3):
    print("meow")

#                               Explanation:
#                               • _ is used when we don't care about the loop variable.
#                               • Same behavior, just cleaner if i is not used inside the loop.

# ------------------------------------------------------------------------------------------------------------
# Example 4: Printing "meow" 3 Times Without a Loop (String Multiplication)
# ------------------------------------------------------------------------------------------------------------

print("meow" * 3)

#                               Output: meowmeowmeow   (all in one line)

# ------------------------------------------------------------------------------------------------------------
# Example 5: Printing on Separate Lines Using \n
# ------------------------------------------------------------------------------------------------------------

print("meow\n" * 3, end="")

#                               Explanation:
#                               • \n creates a new line after each "meow".
#                               • end="" prevents Python from adding extra blank lines.
#                               • Output:
#                                    meow
#                                    meow
#                                    meow


''' ------------------------------------------------------------------------------------------------------------ '''


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                           IMPROVING WITH USER INPUT                                           '''
''' ------------------------------------------------------------------------------------------------------------ '''

#   Improving with User Input:
#   Sometimes the user may provide wrong input. To handle this, we use loops to validate user input.
#   A common way is to use a while loop that repeats until the user enters correct data.

#   Example: Ask the user for a number greater than or equal to 0.
#   If the number is negative → ask again.
#   If the number is valid → break out of the loop.


# --------------------------------------------------------------------------------------------------------------
#                               FIRST VERSION (Using continue & break)
# --------------------------------------------------------------------------------------------------------------

while True:
    n = int(input("What's n? "))      # Asking user for a number

    if n < 0:                         # If the number is negative
        continue                      # Go to next loop iteration (ask again)
    else:
        break                         # Number is valid → exit loop

#   In this version:
#   continue → sends control to the next loop cycle
#   break    → stops the loop completely

#   So if user enters a negative number, it asks again.
#   If input is >= 0, loop ends and program continues.


# --------------------------------------------------------------------------------------------------------------
#                               IMPROVED VERSION (continue removed)
# --------------------------------------------------------------------------------------------------------------

while True:
    n = int(input("What's n? "))      # Asking user for input again
    if n > 0:                         # Accept only positive number
        break                         # Exit loop when valid input is given

# After the loop → print "meow" n times
for _ in range(n):                    # Loop runs exactly n times
    print("meow")


# --------------------------------------------------------------------------------------------------------------
#                               USING FUNCTIONS (Cleaner & Organized)
# --------------------------------------------------------------------------------------------------------------

def main():
    # main() calls meow() with the valid number returned by get_number()
    # we can also use number = get_number() and pass number to the meow fxn ---> meow(number)
    meow(get_number())


def get_number():
    # This loop keeps asking until the user enters a value greater than 0
    while True:
        n = int(input("What's n? "))   # Asking for input
        if n > 0:                      # If valid number
            break                      # Break out of loop

    return n                           # Return it to main()


def meow(n):
    # This prints "meow" n times using a for loop
    for _ in range(n):
        print("meow")


# Start the program
main()

''' ------------------------------------------------------------------------------------------------------------ '''
#   Summary:
#   - We validated input using a while loop.
#   - We simplified code by removing unnecessary continue.
#   - We improved structure using functions.
#   - return sends the value of n back to main().
''' ------------------------------------------------------------------------------------------------------------ '''


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                             MORE ABOUT LISTS                                                 '''
''' ------------------------------------------------------------------------------------------------------------ '''

#   Consider the Hogwarts world from Harry Potter.
#   We have a list of students and we want to print their names.

#   Create a file: hogwarts.py
#   Begin with the following list:


# --------------------------------------------------------------------------------------------------------------
#                                      ACCESSING LIST ELEMENTS USING INDEX
# --------------------------------------------------------------------------------------------------------------

students = ["Hermione", "Harry", "Ron"]

print(students[0])      # prints Hermione (0th index)
print(students[1])      # prints Harry (1st index)
print(students[2])      # prints Ron (2nd index)

#   Lists start from index 0.
#   So: students[0] = Hermione, students[1] = Harry, students[2] = Ron


# --------------------------------------------------------------------------------------------------------------
#                                      ITERATING OVER LIST USING FOR LOOP
# --------------------------------------------------------------------------------------------------------------

students = ["Hermione", "Harry", "Ron"]

for student in students:        # Loop runs once for each name in the list
    print(student)              # print each student's name

#   Here, we use 'student' instead of '_' because we are using this value inside the loop.


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                USING len() TO GET LIST LENGTH                                                     '''
''' ------------------------------------------------------------------------------------------------------------ '''

#   Imagine we want to print both:
#   1. Student position (1, 2, 3…)
#   2. Student name

students = ["Hermione", "Harry", "Ron"]

for i in range(len(students)):                 # range(3) → 0, 1, 2
    # i+1 prints position, students[i] prints name
    print(f"{i + 1}. student is: {students[i]}")

#   len(students) dynamically tells the size of the list.
#   Works even if more students are added later.

''' ------------------------------------------------------------------------------------------------------------ '''
#   Summary:
#   - students[index] → access individual list elements
#   - for student in students → loop directly over names
#   - range(len(students)) → loop using index numbers
#   - len(list) → gives total number of items in the list
''' ------------------------------------------------------------------------------------------------------------ '''


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                               DICTIONARIES IN PYTHON                                         '''
''' ------------------------------------------------------------------------------------------------------------ '''

#   Dictionaries (dicts) are a data structure in Python that associate keys with values.
#   While lists store multiple values by index, dicts allow us to use words (keys) to access values.

#   Example: Assigning students to Hogwarts houses

# --------------------------------------------------------------------------------------------------------------
'''                                   USING TWO LISTS (LESS IDEAL)                                           '''
# --------------------------------------------------------------------------------------------------------------

students = ["Hermione", "Harry", "Ron", "Draco"]
houses = ["Gryffindor", "Gryffindor", "Gryffindor", "Slytherin"]

#   Here, we rely on the order of lists:
print(students[0], houses[0])    # Hermione Gryffindor
print(students[1], houses[1])    # Harry Gryffindor
print(students[2], houses[2])    # Ron Gryffindor
print(students[3], houses[3])    # Draco Slytherin

#   Works, but cumbersome as the lists grow larger.

# --------------------------------------------------------------------------------------------------------------
'''                                   USING DICTIONARY (BETTER)                                              '''
# --------------------------------------------------------------------------------------------------------------

students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}

#   Accessing values using keys
print(students["Hermione"])       # Gryffindor
print(students["Harry"])          # Gryffindor
print(students["Ron"])            # Gryffindor
print(students["Draco"])          # Slytherin

#   {} → curly braces are used to define a dictionary
#   Keys (student names) give access to values (houses)


# --------------------------------------------------------------------------------------------------------------
'''                           ITERATING THROUGH KEYS IN A DICTIONARY                                         '''
# --------------------------------------------------------------------------------------------------------------

for student in students:           # Loop iterates through keys only
    print(student)                 # prints student names only

#   To print both key and value (student and house):
for student in students:
    # prints student name and corresponding house
    print(student, students[student])

#   To make output cleaner with a comma:
for student in students:
    # prints like: Hermione, Gryffindor
    print(student, students[student], sep=", ")


# --------------------------------------------------------------------------------------------------------------
'''                           LIST OF DICTIONARIES (STORING MORE INFORMATION)                                '''
# --------------------------------------------------------------------------------------------------------------

students = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
]

#   Each student is represented as a dictionary inside a list
#   None indicates no value assigned (e.g., Draco's patronus)

for student in students:
    # Access each value in the dict using its key
    print(student["name"], student["house"], student["patronus"], sep=", ")

#   Output will be:
#   Hermione, Gryffindor, Otter
#   Harry, Gryffindor, Stag
#   Ron, Gryffindor, Jack Russell terrier
#   Draco, Slytherin, None

''' ------------------------------------------------------------------------------------------------------------ '''
#   Summary:
#   - dicts associate keys with values
#   - Access dict values with dict[key]
#   - Use for loop to iterate through keys
#   - Use list of dicts to store multiple attributes per item
#   - None → represents no value
''' ------------------------------------------------------------------------------------------------------------ '''


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                 MARIO BLOCKS                                                '''
''' ------------------------------------------------------------------------------------------------------------ '''

#   In the classic game Mario, the hero jumps over bricks.
#   Let’s create a textual representation of Mario blocks in Python.

# --------------------------------------------------------------------------------------------------------------
'''                              PRINTING SINGLE BLOCKS (INEFFICIENT)                                        '''
# --------------------------------------------------------------------------------------------------------------

print("#")
print("#")
print("#")

#   Notice: We are repeating the same code over and over.
#   Not efficient if we want more bricks.


# --------------------------------------------------------------------------------------------------------------
'''                                USING FOR LOOP TO PRINT COLUMNS                                           '''
# --------------------------------------------------------------------------------------------------------------

for _ in range(3):       # Loop runs 3 times
    print("#")           # Prints "#" each time

#   This prints a column of bricks efficiently.
#   We use "_" as a dummy variable since we don’t need its value.


# --------------------------------------------------------------------------------------------------------------
'''                               USING FUNCTIONS FOR COLUMNS                                                '''
# --------------------------------------------------------------------------------------------------------------


def main():
    print_column(3)      # Call function to print 3 bricks in a column


def print_column(height):
    for _ in range(height):
        print("#")       # Prints "#" height times


# Start program
main()

#   Now the column can grow as much as we want without changing the code.


# --------------------------------------------------------------------------------------------------------------
'''                               PRINTING ROWS HORIZONTALLY                                                 '''
# --------------------------------------------------------------------------------------------------------------


def main():
    print_row(4)         # Call function to print 4 bricks in a row


def print_row(width):
    print("#" * width)   # Multiply string "#" by width to print horizontal row


main()

#   Now we can print left-to-right blocks as well.


# --------------------------------------------------------------------------------------------------------------
'''                               PRINTING SQUARES (ROWS + COLUMNS)                                          '''
# --------------------------------------------------------------------------------------------------------------


def main():
    print_square(3)      # Call function to print 3x3 square of bricks


def print_square(size):

    # Loop through each row
    for i in range(size):

        # Loop through each brick in the row
        for j in range(size):

            print("#", end="")    # Print brick without moving to next line

        print()                    # Move to next row (blank line)


main()





def main():

    print_column(get_input())


def get_input():
    while True:
        n = int(input("Enter value for n: "))

        if n > 0:
            return n


def print_column(n):
    for i in range(n):
        for j in range(n):
            print("#", end= "")  
        print()  
main()

print("\n")


#   Outer loop → handles rows
#   Inner loop → handles bricks in each row
#   print() → moves to next line after each row


# --------------------------------------------------------------------------------------------------------------
'''                               FURTHER ABSTRACTION (USING ROW FUNCTION)                                   '''
# --------------------------------------------------------------------------------------------------------------


def main():
    print_square(3)      # Print 3x3 square using row function


def print_square(size):
    for i in range(size):
        print_row(size)  # Call row function for each row


def print_row(width):
    print("#" * width)   # Print a row of bricks horizontally


main()

#   This version separates the concerns:
#   - print_square() → handles vertical stacking of rows
#   - print_row()    → handles horizontal printing of bricks
#   - Makes code easier to reuse for bigger grids


def main():
    print_square(get_input())


def get_input():
    while True:
        n = int(input("Enter value for n: "))

        if n > 0:
            return n
        
def print_row(n):
    for j in range(n):
        print("#", end="")   

def print_square(n):
    for i in range(n):
        print_row(n)
        print() 

main()


# --------------------------------------------------------------------------------------------------------------
'''                                           SUMMING UP                                                     '''
# --------------------------------------------------------------------------------------------------------------

#   In this lecture, we learned:
#   - Loops: for loops can reduce repetitive code
#   - while loops: used to repeat until condition is met (previous examples)
#   - len(): find the length of a list
#   - Lists: store multiple values
#   - Dictionaries: associate keys with values
#   - Functions: can abstract repeated logic for rows, columns, and squares
#   - String multiplication: "#" * width prints repeated symbols horizontally

''' ------------------------------------------------------------------------------------------------------------ '''


''' ---------------------------------------------------------------------------------------------------------- '''
#            Lecture 03
''' ---------------------------------------------------------------------------------------------------------- '''
#                     1. Exceptions
#                     2. Runtime Errors
#                     3. try
#                     4. else
#                     5. Creating a Function to Get an Integer
#                     6. pass
#                     7. Summing Up


'''                                                 1. EXCEPTIONS                                                  '''
#   Exceptions:              Exceptions are problems that occur while your program is running.

#                           Example: If you forget a quotation mark → Python gives a syntax error.

#                           Create a new file: hello.py
#                           Type the following code with a mistake:

''' print("hello, world)  '''

#                           This will cause an error because the quotation mark is missing.

#                           Syntax errors happen when the code is typed incorrectly.


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                             2. RUNTIME ERRORS                                                  '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   Runtime Errors:          These errors happen while the program is running.

#                           Example: The user types a word instead of a number.

#                           Create number.py and type:

x = int(input("What's x? "))
print(f"x is {x}")

#                           If the user types cat instead of a number, we get:

#                           ValueError: invalid literal for int()

#                           This means Python tried to convert "cat" to an integer, but failed.

#                           To prevent this, we must “handle errors” properly.

''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                     3. try                                                      '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   Using try:               try allows us to test code that might cause an error.

#                           Updated version:

try:
    x = int(input("What's x? "))
    print(f"x is {x}")
except ValueError:
    print("x is not an integer")

#                           If user enters a number → works fine.
#                           If user enters cat → error message displayed.



''' ------------------------------------------------------------------------------------------------------------ '''
'''                              BEST PRACTICE: TRY ONLY THE RISKY LINE                                          '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   It's better to try only the line that may fail.

try:
    x = int(input("What's x? "))
except ValueError:
    print("x is not an integer")

print(f"x is {x}")

#   But now we get a problem:
#   If user enters cat → x is never assigned → NameError occurs.

#   Why? Because the conversion failed, so x was not created at all.


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                      else                                                     '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   Using else:              else runs only if try does NOT cause an error.

try:
    x = int(input("What's x? "))
except ValueError:
    print("x is not an integer")
else:
    print(f"x is {x}")

#   Now:
#   If input is valid → else block runs.
#   If input is invalid → except runs, and program continues safely.


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                 IMPROVING CODE WITH LOOPS + try                                              '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   If the user enters wrong input, we should ask again until they enter correctly.

while True:
    try:
        x = int(input("What's x? "))
    except ValueError:
        print("x is not an integer")   # Ask again if wrong input
    else:
        break                          # Valid input → exit loop

print(f"x is {x}")

#   Explanation:
#   while True → loop forever until break happens.
#   except → shows message and repeats.
#   else → breaks the loop when the input is correct.



''' ------------------------------------------------------------------------------------------------------------ '''
'''                           CREATING A FUNCTION TO GET A VALID INTEGER                                         '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   Better code structure using functions.


# ----------
# CODE 1  
# ----------

def main():
    x = get_int()                      # call function to get a valid number
    print(f"x is {x}\n")                 # print the final valid value


def get_int():
    # Keep asking until user gives correct integer
    while True:
        try:
            n = int(input("\nWhat's x? "))    # try converting input to integer
        except ValueError:
            print("x is not an integer")    # if wrong input, show message
        else:
            break                           # if no error, break the loop

        return n                            # return the valid number


main()  # start program



# ----------
# CODE 2 
# ----------

def main():
    x = get_int()                      # call function to get a valid number
    print_result(x)                 # display the final value


def print_result(n):
    print(f"Value of x is {n}\n")
    
def get_int():
    # Loop until a correct integer is given
    while True:
        try:
            n = int(input("\nWhat's x? "))    # try to convert input
        except ValueError:
            print("x is not an integer")    # print error message
        else:
            return n                        # return valid integer


main()  # program entry point




# ----------
# CODE 3  
# ----------

def main():
    x = get_int()                      # get number from user
    print_result(x)                 # print result

def print_result(n):
    print(f"Value of x is {n}\n")

def get_int():
    # Ask repeatedly until correct integer
    while True:
        try:
            n = int(input("\nWhat's x? "))    # convert input to integer
            return n                        # original bug kept as it is
        except ValueError:
            print("x is not an integer")    # show error message


main()  # run program



# ----------
# CODE 4  
# ----------

def main():
    x = get_int()                      # get valid number
    print_result(x)                 # print final answer


def print_result(n):
    print(f"Value of x is {n}")


def get_int():
    # Keep asking user until a valid integer is entered
    while True:
        try:
            return int(input("What's x? "))   # try returning integer
        except ValueError:
            print("x is not an integer")      # print error on invalid input


main()  # starting point



# ----------
# CODE 5  
# ----------

def main():
    x = get_int()          # get valid number (string)
    k = type_cast(x)       # convert to int
    print_result(k)

def type_cast(x):
    z = int(x)             # convert string to int
    return z

def print_result(n):
    print(f"Value of x is {n}\n")

def get_int():
    # Keep asking user until a valid integer is entered
    while True:
        y = input("\nWhat's x? ")  # get input as string
        try:
            int(y)                 # just test if it's valid
            return y               # return string (your original logic)
        except ValueError:
            print("x is not an integer.")

main()



''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                     pass                                                     '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   pass:                    pass is a keyword that does nothing.

#                           Sometimes we create except blocks but don’t want to write code inside yet.


def main():
    x = get_int()                      # get valid number
    print(f"x is {x}")                 # print final answer


def get_int():
    # Keep asking user until a valid integer is entered
    while True:
        try:
            x = int(input("What's x? "))
            return x
        except ValueError:
           pass     # do nothing for now


main()  # starting point




def main():
    x = get_int("What's x? ")                      # get valid number
    print(f"x is {x}")                 # print final answer


def get_int(z):
    # Keep asking user until a valid integer is entered
    while True:
        try:
            return int(input(z))
        except ValueError:
           pass     # do nothing for now


main()  # starting point




#   pass helps avoid errors when a block cannot be empty.


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                   SUMMING UP                                                  '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   Summary:
#   • Exceptions = errors during program execution
#   • try = test risky code
#   • except = run if an error happens
#   • else = run when no error happens
#   • while True + try = ask until user enters valid data
#   • pass = placeholder that does nothing
#   • Functions make code cleaner and reusable
''' ------------------------------------------------------------------------------------------------------------ '''





''' ---------------------------------------------------------------------------------------------------------- '''
#            Lecture 04
''' ---------------------------------------------------------------------------------------------------------- '''
#                     1. Libraries
#                     2. Random
#                     3. Statistics
#                     4. Command-Line Arguments
#                     5. slice
#                     6. Packages
#                     7. APIs
#                     8. Making Your Own Libraries
#                     9. Summing Up


'''                                                 1. LIBRARIES                                                  '''
#   Libraries:             Libraries are pre-written code that you or others can use in your program.

#                           Python allows you to share functions or features with others as "modules".

#                           For example, if you copy code from an old project, you can create a module
#                           or library to reuse in a new project.


'''   Python Modules Functionality '''

'''  .py file is a module.

-    module contain python codes with three kind of reusable elements.
-    01. variable
-    02. function
-    03. classes
'''
'''                           =====================================
-                             |             import                 |  
-                             =====================================
'''
# 1. import os        : Functionality => Interact with the operating system; work with files, folders, and directories.

# 2. import flask     : Functionality => Build web applications and APIs using a lightweight web framework.

# 3. import math      : Functionality => Provides mathematical functions like sqrt, factorial, pi, trigonometry.

# 4. import random    : Functionality => Generate random numbers, choose random items, shuffle lists.

# 5. import requests  : Functionality => Make HTTP requests to websites and APIs, fetch data from the web.

# 6. import datetime  : Functionality => Work with dates and times, perform date arithmetic.

# 7. import json      : Functionality => Parse JSON data, convert Python objects to JSON format and vice versa.

# 8. import re        : Functionality => Work with regular expressions for pattern matching in

# 9. import numpy     : Functionality => Perform numerical computations, work with arrays and matrices.

# 10. import pandas   : Functionality => Data manipulation and analysis, work with tabular data using DataFrames.

# 11. import matplotlib: Functionality => Create static, animated, and interactive visualizations in Python.


''' TYPES OF MODULES IN PYTHON '''

# 1. Built-in Modules: These are the modules that come pre-installed with Python.
#    Examples: os, sys, math, random, datetime, json, re, etc.
#    Functionality: Used for performing common tasks without installing anything extra.

# 2. Third-Party Modules: These are the modules that are not included with Python by default.
#    We can install them using pip.
#    Examples: requests, numpy, pandas, matplotlib, flask, django, etc.
#    Functionality: Provide additional features and tools for specific tasks like web development, data analysis, and visualization.

# 3. User-Defined Modules: These are the modules that we create ourselves.
#    We can create a module by writing a Python file with functions, classes, and variables.
#    Functionality: Helps to organize our code into reusable pieces for better structure and readability.


'''                           
-                                        keywords    
-                                 ======================       
-                                 01. predefined keywords  

-                                 02. reserve keywords    
'''




''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                    2. RANDOM                                                   '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   random:  random is a built-in Python library used to generate random data.

#                                         We can import the library using import keyword.


# =======================================================
'''                     OPEN LOCAL FILES:             '''
# ------------------------------------------------------
''' We can run our loacl file using this below code  '''
# =======================================================


import os

# Path to your local music file
music_file = r"C:\Users\samee\Downloads\ramsiyaram.mp3"

# Open and play the file
os.startfile(music_file)





# =======================================================
'''                     VLC PLAYER                    '''
# ------------------------------------------------------
''' We can also run our vlc program using below code '''
# =======================================================


import vlc                 # pip install python-vlc
import time

# Full path to VLC executable
vlc_exe_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"

# Create VLC instance with your exe path
vlc_instance = vlc.Instance(f'--plugin-path={vlc_exe_path}')

# Path to your song
song_file = r"C:\Users\samee\Downloads\ramsiyaram.mp3"

# Create media player
player = vlc_instance.media_player_new()
media = vlc_instance.media_new(song_file)
player.set_media(media)

# Play the song
player.play()
time.sleep(1)  # wait to start

print("Playing:", song_file)
print("Commands: p = pause, r = resume, s = stop, q = quit")

# Terminal controls
while True:
    command = input("Enter command: ").lower()
    
    if command == "p":
        player.pause()
        print("Paused")
    elif command == "r":
        player.play()
        print("Resumed")
    elif command == "s":
        player.stop()
        print("Stopped")
    elif command == "q":
        player.stop()
        print("Exiting")
        break
    else:
        print("Invalid command! Use p, r, s, or q")





# ----------
# CODE 1
# ----------
import random

coin = random.choice(["heads", "tails"])   # randomly choose one item from list
print(coin)

#                                           The choice function takes a sequence (like a list) and returns
#                                           a random element.



# ----------
# CODE 2
# ----------

#                                           from ... import ... lets you import only specific functions or classes from a 
#                                           module instead of the whole module.

#                                           This allows you to use the functions directly without writing the module name
#                                           each time.

#                                           We can import multiple functions at once like: from random import 
#                                           choice, randint.

# Example: 

from random import choice                   # We can also import a specific function using from ... import:


coin = choice(["heads", "tails"])           # directly use choice
print(coin)


# ----------
# CODE 3
# ----------
import random                      # random.randint(a, b) generates a random integer between a and b:


number = random.randint(1, 10)     # random number between 1 and 10
print(number)




''' from random import choice, randint

coin = choice(["heads", "tails"])
print(coin)

number = randint(1, 10) 
print(number)
'''





# ----------
# CODE 4
# ----------
import random                      # random.shuffle(x) shuffles a list in place:

cards = ["jack", "queen", "king"]
random.shuffle(cards)               # shuffle the list
for card in cards:
    print(card)


''' ⭐ Super Shortcut to Remember  '''

# Function type	Example	Returns Value?

# Gives new output	choice(), randint(), len(), sorted()	✅ Yes

# Changes existing data	shuffle(), append(), sort()     	❌ No (returns None)

''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                 3. STATISTICS                                                '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   statistics:  Python has a built-in statistics library to calculate statistical values.

# ----------
# CODE 1
# ----------

import statistics

x = statistics.mean([100, 90])
print(f"The mean value of 100 and 90 is: {x}")  # calculate mean (average) of a list o/p: 95

                                  
''' ------------------------------------------------------------------------------------------------------------ '''
'''                                     4. COMMAND-LINE ARGUMENTS                                              '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   sys module:  Allows your program to take input from the command line.




''' sys.argv is just a list that stores whatever you type after the python file name.

#Example:

# If we run:
# python file.py Hello World  '''


# Then:

''' ============================================================  '''

import sys

sys.argv = ["file.py", "Hello", "World"]

for arg in sys.argv:
    print(arg)
''' ============================================================  '''



# sys.argv[0] → "file.py"

# sys.argv[1] → "Hello"

# sys.argv[2] → "World"




''' sys.argv automatically creates a list of strings based on what you type in the command line. '''

# ✅ Simple Explanation

# Whenever we run a Python file like this:

''' python file.py Sameer '''

# Python automatically creates:

sys.argv = ["file.py", "Sameer"]


# It always creates a list of strings, even if you type numbers.

# ✅ Why does this work?

# Because sys.argv[1] always contains the first argument after the file name, as a string.

# So if you write:

print("hello, my name is", sys.argv[1])


# And run:

# python file.py Sameer

# Output:
# hello, my name is Sameer

''' ⭐ Key Point '''

# ✔ sys.argv = a list created automatically by Python
# ✔ Contains whatever you typed, but always as strings
# ✔ Works exactly like a list

''' ============================================================  '''
import sys

sys.argv = ["checkPythonPrg.py", "Sameer", "Sharma"]

for arg in range(len(sys.argv)):
    print("hello, my name is", sys.argv[arg])
''' ============================================================  '''



# ----------
# CODE 1
# ----------
import sys                                 # (sys) is for system

print("hello, my name is", sys.argv[1])   # sys.argv[1] = first argument after the script name (argv = argument vector)

#                                           Problem: If no argument is given, IndexError occurs.
#                                           Use try-except to handle:


# ----------
# CODE 2
# ----------
import sys

try:
    print("hello, my name is", sys.argv[1])
except IndexError:
    print("Too few arguments")



# ----------
# CODE 3
# ----------

import sys

if len(sys.argv) < 2:
    print("Too few arguments")
elif len(sys.argv) > 2:
    print("Too many arguments")
else:
    print("hello, my name is", sys.argv[1])



# ----------
# CODE 4
# ----------

import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments")    # exit program
elif len(sys.argv) > 2:
    sys.exit("Too many arguments")

print("hello, my name is", sys.argv[1])



import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments")

for arg in sys.argv:             # skip first element (script name)
    print("hello, my name is", arg)


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                        5. SLICE                                                   '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   slice:  Allows you to select a portion of a list.


# ----------
# CODE 1
# ----------
import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments")

# for arg in sys.argv[1:-1]:         # we can also reduce the input value using negative value

for arg in sys.argv[1:]:             # skip first element (script name)
    print("hello, my name is", arg)



''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                      6. PACKAGES                                                 '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   Packages:  Third-party libraries that extend Python functionality.
#              Installed via pip from PyPI.




'''                                                  # PIP                                                           '''
# Pip:                     Pip is the package manager for Python. We can use pip to install
#                          modules in our program. It comes pre-installed in Python.
#                          To install a module using pip, use the following command
#                          in terminal or command prompt:

''' Example: pip install module_name '''

# Some common pip commands are:

# 1. - Install a module     :          pip install module_name
#     Function              :          Installs a Python package from PyPI.

# 2. - Upgrade a module     :          pip install --upgrade module_name
#     Function              :          Updates an already installed package to the latest version.

# 3. - Uninstall a module   :          pip uninstall module_name
#     Function              :          Removes an installed Python package.

# 4. - List all installed modules  :     pip list
#     Function                     :     Shows all Python packages installed in your environment.

# 5. - Show module info      :         pip show module_name
#     Function               :         Displays detailed info about a specific package (version, location, dependencies).

# 6. - Search for a module   :         pip search module_name
#     Function               :         Finds packages on PyPI matching the search keyword. *(Deprecated in latest pip)*

# 7. - Freeze installed modules    :   pip freeze
#     Function                     :   Lists installed packages in a format suitable for `requirements.txt`.

# 8. - Check pip version     :         pip --version
#     Function               :         Shows the current pip version installed.

# 9. - Install from requirements   :   pip install -r requirements.txt
#     Function                     :   Installs all packages listed in a requirements file.

# 10. - Show outdated packages     :   pip list --outdated
#     Function                     :   Lists all installed packages that have newer versions available.

# 11. - Show package dependencies  :  pip show module_name
#     Function                     :  Displays what other packages a module depends on.



# ----------
# Example: cowsay package
# ----------

# pip install cowsay

import cowsay
import sys

if len(sys.argv) == 2:
    cowsay.cow("hello, " + sys.argv[1])    # cow speaks if I enter Mr.Sameer Sharma

# Output:
'''   ________________________
| hello, Mr. Sameer Sharma |
  ========================
-                        \
-                         \
-                          ^__^
-                          (oo)\________
-                          (__)\        )\/\
-                               ||-----w |
-                              ||      ||
'''


# ----------
# CODE 2
# ----------
import cowsay
import sys

if len(sys.argv) == 2:
    cowsay.trex("hello, " + sys.argv[1])   # t-rex speaks


''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                       7. APIs                                                   '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   APIs:  API stands for Application Programming Interface.

''' Simple Meaning '''
#  An API allows your program to communicate with other programs, services, or servers.

#In our own words

# ✔  API = Communication system between your application (shop) and server (warehouse).
# ✔  our app requests data → API carries the request to the server → server sends back the response through the API.


''' Example '''

# 💬 Shop = Your app
# 📦 Warehouse = Server
# 🛒 Customer = User

''' Customer (user) wants a product. '''

#                                            Shop (your app) does NOT store all products inside it.

#                                            Shop contacts the warehouse (server) to get the product.

#                                            API is the delivery boy who:

#                                            takes the request to the warehouse

#                                            brings the response/product back to the shop

#                                            So API = the messenger between app and server.

''' Why APIs Are Useful '''

#                                            we can use powerful features without writing everything yourself

#                                            You can connect to:

#                                            Google Maps

#                                            Weather services

#                                            Payment systems

#                                            Chat apps

#                                            Databases

#                                            Machine Learning models

#                                            Very Short Definition (Exam/Interview)

#                                            API is a software interface that enables communication between two applications.


# ----------
# Example: requests package to access iTunes API
# ----------

# pip install requests

import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get(
    "https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1]
)
print(response.json())   # JSON response from API


# ----------------------------------------------
''' Improved readability with json module '''
# ----------------------------------------------

#                                            we use JSON to make data more readable and easy to work with in APIs and programs.

#                                            Here’s a clean explanation you can paste into your notes 👇

''' JSON '''

#                                            JSON stands for JavaScript Object Notation.

#                                            It is a lightweight, easy-to-read format used for sending data between applications.

''' Why JSON Makes Code More Readable '''

# ✔ JSON stores data in key–value pairs, which looks like a Python dictionary
# ✔ Very clean structure
# ✔ Easy to understand
# ✔ Easy to send/receive data using APIs
# ✔ Language-independent (works with almost every programming language)



import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get(
    "https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1]
)
print(json.dumps(response.json(), indent=2))   # JSON response from API



# ==================================================
''' ============================================= '''
import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get(
    "https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1]
)

o = response.json()                   # store JSON response Java Script Object Notation
for result in o["results"]:
    print(result["trackName"])        # print track names






''' ------------------------------------------------------------------------------------------------------------ '''
'''                                           8. MAKING YOUR OWN LIBRARIES                                        '''
''' ------------------------------------------------------------------------------------------------------------ '''
''' Test code: '''
#==================#

def main():
    name = input("What's your name: ")
    hello(name)
    goodbye(name)

def hello(name):
    print(f"Hello! {name}\n")

def goodbye(name):
    print(f"Goodbye! {name}\n")

main()



#   we can create your own modules to reuse or share functions.

# ----------
# CODE 1 (sayings.py)
# ----------
def main():
    name = input("What's your name? ")
    hello(name)
    goodbye(name)


def hello(name):
    print("Hello! ", name)

def goodbye(name):
    print("Goodbye! ", name)


''' When we use this keyeord in our own code then user can oly use my-
 - function and variable which is define in my own main fxn '''

if __name__ == "__main__":    
    main()


# ----------
# CODE 2 (say.py)
# ----------
import sys

''' WE CAN IMPORT OUR ONE FILE TO ANOTHER  '''
from sayings import goodbye     

if len(sys.argv) == 2:
    goodbye(sys.argv[1])     # use function from custom module



''' =================================================================== '''
# ⭐ FINAL SUPER SIMPLE EXPLANATION

#                                                      Direct run → You are the boss → Python runs main()

#                                                      Import run → You are using file as library → Python does NOT run extra code
#                                                      (only functions become available)

#                                                      This is why "only import file statements" print
#                                                      and main() does NOT run when imported.

''' If we don't use {if __name__ == "__main__": } in our file then ANYONE can import your file and
    automatically run your full code without your permission. '''


# ⭐ Why this is IMPORTANT

#                                                      Using if __name__ == "__main__" basically says:

#                                                      “This code will run ONLY when I run this file directly.
#                                                      If someone tries to import it, DO NOT run my main code.”

# This protects:

# passwords

# private logic

# sensitive prints

# database connections

# API keys

# internal functions

# your main program flow



''' 🧠 Final Conclusion
# ✔ Yes, WITHOUT if __name__ == "__main__"     '''


#                                                     Our complete code runs automatically when someone imports your file.

# ✔ WITH if __name__ == "__main__"

#                                                    Our code is protected. Only WE control when the main program runs.

''' ====================================================================== '''

''' ------------------------------------------------------------------------------------------------------------ '''
'''                                                  SUMMING UP                                                   '''
''' ------------------------------------------------------------------------------------------------------------ '''
#   Summary:
#   • Libraries = reusable code / modules
#   • Random = generate random data (choice, randint, shuffle)
#   • Statistics = calculate mean, median, etc.
#   • Command-Line Arguments = sys.argv, sys.exit
#   • Slice = select portion of a list
#   • Packages = third-party libraries via pip
#   • APIs = connect to external services
#   • Custom Libraries = create your own modules for reuse
''' ------------------------------------------------------------------------------------------------------------ '''









#   Execute this file using (.py file) extension in terminal or command prompt.
# Module: A module is a file containing code written by somebody else
#         (usually to solve a specific problem), which can be imported
#         and used in your program.


print("----------------------------------------------------------")
print("# Q3. Install an External Module and use it to perform an ")
print("      operation to your interest. (like pip install play-sound)")
print("----------------------------------------------------------\n\n")

# Example using the 'playsound' module to play a sound file.
# First, make sure to install the module using: pip install playsound


# Load an audio file (make sure to have a valid audio file path)

audio = AudioSegment.from_mp3(r"C:\Users\samee\Downloads\song.mp3")
play(audio)

print("\n---------------------------------------------------------\n\n")


print("---------------------------------------------------------")
print("# Q4. Write a python program to print the contents of a ")
print("      a directory using the os module. ")
print("---------------------------------------------------------\n")

print(os.listdir())  # prints the contents of the current directory

print("\n---------------------------------------------------------\n\n")

# Python Character Set #
# ====================================================================================================
# Letters - A to Z, a to z
# Digits - 0 to 9
# Special Symbols - *, +, -, / etc.
# Whitespaces - Blank Space, tab, carriage return, newline, formfeed
# Other Characters - Python can process All ASCII and Unicode characters as part of data or literals
# =====================================================================================================

# Variables
print("*************************************************")
print("# Understanding On Variables #")
print("*************************************************\n")

age = 21
print(age)
age += 1
print(age, type(age))
# we can't write like age = "21" ==> age +=1 ==> print(age) ==>  Error
# we only concatinate value with it's own data types like [str + str] && [int + int] etc.
# ways to concatinate different data types together.
print("\n*****************************************************")
print("# ways to concatinate different data types together.")
print("*****************************************************\n")

age_1 = 22
age_1 += 1
print("Rohan's age is: "+str(age))  # Type-Casting integer to intger+string

print("Value of ", 23, "+", 25, " = ", 25+35)
print("\n")

# Understanding on  Variables
print("*******************************************")
print("# Understanding on Variables #")
# Variable = A container for a value (string, integer, float, boolean)
#            A variable behaves as if it was the value it contains.
print("*******************************************\n")


# sum = 0

# for i in range(1, 11):
#     sum += i * 2
#     if i != 10:
#         print(i*2, end=" + ")
#     else:
#         print(i*2, end=" = ")

# print(sum)


# Python Topics:

# 1. Functions, Variables & Data Types
# 2. Conditionals
# 3. Loops
# * Exceptions
# 4. Libraries
# 5. Unit Tests
# 6. File I/O
# 7. Regular Expressions
# 8. Object-Oriented Programming (OOP)


 