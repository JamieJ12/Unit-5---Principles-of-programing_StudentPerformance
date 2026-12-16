from shape import Shape


class Square(Shape):
    colour = "\033[33m"  # amber (ANSI yellow)
    rows = (
        "* * * * *",
        "* * * * *",
        "* * * * *",
        "* * * * *",
        "* * * * *",
    )
    email_template = (
        "To: {email}\n"
        "Subject: Pass\n"
        "Well done, you passed."
    )
