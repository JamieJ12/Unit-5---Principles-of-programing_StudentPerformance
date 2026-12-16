RESET = "\033[0m"


class Shape:
    """Behaviour shared by every shape. Subclasses set colour, rows and email_template."""

    colour = ""
    """Shape to be drawn on the terminal """
    rows = ()
    email_template = ""

    def draw(self):
        for row in self.rows:
            print(f"{self.colour}{row}{RESET}")

    def notify(self, email_address):
        print("[MOCK EMAIL]")
        print(self.email_template.format(email=email_address))
