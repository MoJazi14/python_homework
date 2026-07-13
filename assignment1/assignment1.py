# Task 1:
def hello():
    return "Hello!"

# Task 2: Greet with a Formatted String
def greet(name):
    return f"Hello, {name}!"

# Task 3: Calculator
def calc(a, b, operation="multiply"):
    try:
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            return a / b
        elif operation == "modulo":
            return a % b
        elif operation == "int_divide":
            return a // b
        elif operation == "power":
            return a ** b
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"

# Task 4: Data Type Conversion
def data_type_conversion(value, data_type):
    try:
        if data_type == "int":
            return int(value)
        elif data_type == "float":
            return float(value)
        elif data_type == "str":
            return str(value)
    except ValueError:
        return f"You can't convert {value} into a {data_type}."

# Task 5: Grading System, Using *args
def grade(*args):
    try:
        average = sum(args) / len(args)
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"
    except TypeError:
        return "Invalid data was provided."
    
# Task 6: Use a For Loop with a Range
def repeat(string, count):
    result = ""
    for i in range(count):
        result += string
    return result

# Task 7: Student Scores, Using **kwargs
def student_scores(mode, **kwargs):
    if mode == "mean":
        return sum(kwargs.values()) / len(kwargs)
    elif mode == "best":
        best_name = None
        best_score = None
        for name, score in kwargs.items():
            if best_score is None or score > best_score:
                best_name = name
                best_score = score
        return best_name
    
# Task 8: Titleize, with String and List Operations
def titleize(string):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    words = string.split()
    for i, word in enumerate(words):
        if i == 0 or i == len(words) - 1:
            words[i] = word.capitalize()
        elif word in little_words:
            words[i] = word
        else:
            words[i] = word.capitalize()
    return " ".join(words)

# Task 9: Hangman, with more String Operations
def hangman(secret, guess):
    result = ""
    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"
    return result

# Task 10: Pig Latin, Another String Manipulation Exercise
def pig_latin(text):
    words = text.split()
    result = []
    for word in words:
        if word[0] in "aeiou":
            result.append(word + "ay")
        else:
            i = 0
            while i < len(word) and word[i] not in "aeiou":
                if word[i] == "q" and i + 1 < len(word) and word[i + 1] == "u":
                    i += 2
                    break
                i += 1
            result.append(word[i:] + word[:i] + "ay")
    return " ".join(result)

print(hello())
print(greet("James"))
print(calc(5, 6))
print(calc(5, 6, "add"))
print(calc(20, 5, "divide"))
print(calc(10, 0, "divide"))
print(calc("first", "second", "multiply"))
print(data_type_conversion("110", "int"))
print(data_type_conversion("5.5", "float"))
print(data_type_conversion(7, "float"))
print(data_type_conversion(91.1, "str"))
print(data_type_conversion("banana", "int"))
print(grade(75, 85, 95))
print(grade("three", "blind", "mice"))
print(repeat("up,", 4))
print(student_scores("mean", Tom=75, Dick=89, Angela=91))
print(student_scores("best", Tom=75, Dick=89, Angela=91, Frank=50))
print(titleize("war and peace"))
print(titleize("a separate peace"))
print(titleize("after on"))
print(hangman("difficulty", "ic"))
print(pig_latin("apple"))
print(pig_latin("quiet"))
print(pig_latin("the quick brown fox"))