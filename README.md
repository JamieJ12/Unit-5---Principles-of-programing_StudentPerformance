# Learner Mark Shapes

Type in a mark and an email address. The program draws a shape in the
terminal and prints a pretend email.

- 80 or more: green circle (distinction)
- 50 to under 80: amber square (pass)
- under 50: red triangle (fail)

## Files

- `main.py` - run this one
- `shape.py` - the Shape class everything else uses
- `circle.py`, `square.py`, `triangle.py` - the three shapes
- `shape_factory.py` - picks the shape for a mark
- `validation.py` - checks the mark and the email
- `test_learner_mark.py` - the unit tests

## How to run

You need Python 3. Open a terminal in this folder and type:

    python main.py 85 learner@example.com

(use `python3` if `python` doesn't work)

## How to run the tests

    python -m unittest -v

## System design motivation

I used a factory pattern to display how one set of input in an OOP environment can be handled differently by different objects.
The factory gives the ability to extend what kind of mark ranges behave in a certain manner
