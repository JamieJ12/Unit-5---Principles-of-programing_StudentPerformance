from shape import Shape


class Triangle(Shape):
    colour = "\033[31m"  # red
    rows = (
        "    *",
        "   * *",
        "  * * *",
        " * * * *",
        "* * * * *",
    )
    email_template = (
        "To: {email}\n"
        "Subject: Fail\n"
        "Unfortunately you did not pass this time."
    )
