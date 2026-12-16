from shape import Shape


class Circle(Shape):
    colour = "\033[32m"  # green
    rows = (
        "   * * *",
        " * * * * *",
        " * * * * *",
        " * * * * *",
        "   * * *",
    )
    email_template = (
        "To: {email}\n"
        "Subject: Distinction\n"
        "Congratulations, you achieved a distinction."
    )
