# ============================================================
# PYTHON EXCEPTION HANDLING
# ============================================================
# What is an exception?
#   An error that occurs while a program is running. If it is
#   not handled, the program stops (crashes).
#
# How do we handle it?
#   try     : code that might cause an error
#   except  : what to do if an error occurs
#   else    : runs if no error occurs
#   finally : always runs
#   raise   : trigger an error yourself
#
# Types:
#   Value/Type  : ValueError, TypeError
#   Math        : ZeroDivisionError, OverflowError
#   Data access : IndexError, KeyError
#   Names       : NameError, UnboundLocalError, AttributeError
#   Files       : FileNotFoundError, FileExistsError,
#                 PermissionError, IsADirectoryError,
#                 UnicodeDecodeError
#   Import      : ImportError, ModuleNotFoundError
#   Runtime     : RecursionError, RuntimeError,
#                 NotImplementedError, MemoryError
#   Others      : AssertionError, StopIteration, EOFError,
#                 KeyboardInterrupt, SyntaxError,
#                 ConnectionError, TimeoutError
#   Custom      : exceptions we create ourselves
#
# Demonstration:
#   Each example has its own try/except block. Some ask for
#   input. Errors that are hard or risky to cause for real are
#   simulated with "raise".
# ============================================================

import math


# 1. ValueError
try:
    price = float(input("Enter the product price: "))
    print("Price:", price)
except ValueError:
    print("ValueError: Enter numbers only.")


# 2. TypeError
try:
    marks = [80, 90, "70"]
    print("Total marks:", sum(marks))
except TypeError:
    print("TypeError: Cannot add a number and a string.")


# 3. ZeroDivisionError
try:
    bill = 1200
    friends = int(input("How many friends will split the bill? "))
    print("Each friend pays:", bill / friends)
except ZeroDivisionError:
    print("ZeroDivisionError: The number of friends cannot be 0.")
except ValueError:
    print("ValueError: Enter a whole number.")


# 4. IndexError
try:
    colors = ("Red", "Green", "Blue")
    print(colors[10])
except IndexError:
    print("IndexError: There is no color at this position.")


# 5. KeyError
try:
    menu = {"chai": 80, "coffee": 200}
    item = input("What would you like to order? (chai/coffee): ")
    print("Price:", menu[item])
except KeyError:
    print("KeyError: This item is not on the menu.")


# 6. NameError
try:
    city = "Lahore"
    print(citty)  # spelling is wrong on purpose
except NameError:
    print("NameError: This variable was never created.")


# 7. AttributeError
try:
    numbers = (1, 2, 3)
    numbers.append(4)  # tuples have no append
except AttributeError:
    print("AttributeError: A tuple has no append() method.")


# 8. FileNotFoundError
try:
    with open("result_card.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("FileNotFoundError: result_card.txt was not found.")


# 9. ImportError
try:
    from random import lucky_number
except ImportError:
    print("ImportError: random has no lucky_number.")


# 10. PermissionError (simulate)
try:
    raise PermissionError
except PermissionError:
    print("PermissionError: You don't have permission for this file.")


# 11. OverflowError
try:
    print(math.factorial(5))
    print(2.5 ** 5000)
except OverflowError:
    print("OverflowError: The result is too large for a float.")


# 12. ModuleNotFoundError
try:
    import flying_car
except ModuleNotFoundError:
    print("ModuleNotFoundError: This module is not installed.")


# 13. UnboundLocalError
score = 10


def add_score():
    score = score + 5  # local variable used before it has a value


try:
    add_score()
except UnboundLocalError:
    print("UnboundLocalError: Variable used before a value was assigned.")


# 14. RecursionError
def countdown(n):
    return countdown(n - 1)  # no stopping condition


try:
    countdown(5)
except RecursionError:
    print("RecursionError: The function called itself too many times.")


# 15. AssertionError (asserts are disabled with python -O)
try:
    attendance = 60
    assert attendance >= 75, "Attendance is below 75%"
except AssertionError as error:
    print("AssertionError:", error)


# 16. StopIteration
try:
    players = iter(["Babar"])
    print(next(players))
    print(next(players))
except StopIteration:
    print("StopIteration: No more players in the list.")


# 17. RuntimeError
try:
    data = {"a": 1}
    for key in data:
        data["b"] = 2  # changed the dictionary during the loop
except RuntimeError:
    print("RuntimeError: Dictionary size changed during the loop.")


# 18. NotImplementedError
class Shape:
    def area(self):
        raise NotImplementedError


try:
    Shape().area()
except NotImplementedError:
    print("NotImplementedError: area() is not written yet.")


# 19. FileExistsError
try:
    open(__file__, "x")  # "x" only creates a new file
except FileExistsError:
    print("FileExistsError: This file already exists.")


# 20. IsADirectoryError (Windows raises PermissionError)
try:
    open(".", "r")
except (IsADirectoryError, PermissionError):
    print("A folder cannot be opened like a file.")


# 21. UnicodeDecodeError
try:
    b"\xff".decode("utf-8")
except UnicodeDecodeError:
    print("UnicodeDecodeError: These bytes are not UTF-8 text.")


# 22. SyntaxError (using compile)
try:
    compile("if True print('hi')", "test", "exec")
except SyntaxError:
    print("SyntaxError: The code is written incorrectly.")


# 23. MemoryError (simulate)
try:
    raise MemoryError
except MemoryError:
    print("MemoryError: Ran out of RAM.")


# 24. ConnectionError (simulate)
try:
    raise ConnectionError
except ConnectionError:
    print("ConnectionError: Cannot connect to the internet or server.")


# 25. TimeoutError (simulate)
try:
    raise TimeoutError
except TimeoutError:
    print("TimeoutError: The server took too long.")


# 26. EOFError (simulate)
try:
    raise EOFError
except EOFError:
    print("EOFError: Input ended before anything was received.")


# 27. KeyboardInterrupt (Ctrl+C)
try:
    input("Press Ctrl+C, or Enter to continue: ")
except KeyboardInterrupt:
    print("\nKeyboardInterrupt: The user pressed Ctrl+C.")


# 28. Custom Exception, else aur finally
class UnderAgeError(Exception):
    pass


try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise UnderAgeError("You must be 18 to vote.")
except ValueError:
    print("ValueError: Enter your age as a number.")
except UnderAgeError as error:
    print("UnderAgeError:", error)
else:
    print("You can vote.")
finally:
    print("Program finished.")
