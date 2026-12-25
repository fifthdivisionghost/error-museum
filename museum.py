"""Common Python errors: code that breaks, why it breaks, and code that works."""

EXHIBITS = [
    {"error": "SyntaxError", "broken": "print('hello'",
     "why": "The bracket is never closed, so Python cannot read the line at all.",
     "fixed": "print('hello')"},
    {"error": "IndentationError", "broken": "if True:\nprint('inside')",
     "why": "The body of an if must be indented.",
     "fixed": "if True:\n    print('inside')"},
    {"error": "NameError", "broken": "print(scroe)",
     "why": "No variable has this name. It is often a spelling mistake.",
     "fixed": "score = 10\nprint(score)"},
    {"error": "TypeError", "broken": "print('Age: ' + 20)",
     "why": "+ cannot join text and a number.",
     "fixed": "print('Age: ' + str(20))"},
    {"error": "ValueError", "broken": "print(int('12.5'))",
     "why": "The type is right, but int() cannot read this text.",
     "fixed": "print(int(float('12.5')))"},
    {"error": "ZeroDivisionError", "broken": "total, count = 50, 0\nprint(total / count)",
     "why": "Dividing by zero has no answer, so check for it first.",
     "fixed": "total, count = 50, 0\nprint(total / count if count else 0)"},
    {"error": "IndexError", "broken": "marks = [70, 80]\nprint(marks[2])",
     "why": "Two items sit at positions 0 and 1. Position 2 does not exist.",
     "fixed": "marks = [70, 80]\nprint(marks[-1])"},
    {"error": "KeyError", "broken": "ages = {'riya': 20}\nprint(ages['aman'])",
     "why": "The key is not in the dictionary. get() lets you give a fallback.",
     "fixed": "ages = {'riya': 20}\nprint(ages.get('aman', 'unknown'))"},
    {"error": "AttributeError", "broken": "point = (1, 2)\npoint.append(3)",
     "why": "Tuples cannot be changed, so they have no append().",
     "fixed": "point = [1, 2]\npoint.append(3)\nprint(point)"},
]


def stage(exhibit):
    """Syntax problems stop a program before it starts. The rest happen mid-run."""
    try:
        compile(exhibit["broken"], "<exhibit>", "exec")
    except SyntaxError:
        return "before running"
    return "while running"


def run(source):
    """Run one of the exhibits above. Return the error's name, or None."""
    try:
        exec(compile(source, "<exhibit>", "exec"), {})
    except Exception as error:
        return type(error).__name__
    return None


def family(name):
    """The chain of parent classes, such as KeyError > LookupError > Exception."""
    kinds = {kind.__name__: kind for kind in
             (SyntaxError, IndentationError, NameError, TypeError, ValueError,
              ZeroDivisionError, IndexError, KeyError, AttributeError)}
    names = [kind.__name__ for kind in kinds[name].__mro__]
    return names[:names.index("Exception") + 1]
