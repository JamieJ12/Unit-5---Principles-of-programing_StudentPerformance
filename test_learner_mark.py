"""Unit tests, one group per requirement in the URD.

Run with:  python -m unittest -v
"""

import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

from circle import Circle
from main import main
from shape import Shape
from shape_factory import create_shape
from square import Square
from triangle import Triangle

GREEN = "\033[32m"
AMBER = "\033[33m"
RED = "\033[31m"
EMAIL = "learner@example.com"


def run(*args):
    """Run the CLI once and return (exit code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = main(list(args))
    return code, out.getvalue(), err.getvalue()


class TestBusinessRules(unittest.TestCase):
    """Section 5: mark bands."""

    def test_band_boundaries_are_inclusive_at_the_lower_end(self):
        cases = [
            (100, Circle),
            (80, Circle),
            (79.99, Square),
            (50, Square),
            (49.99, Triangle),
            (0, Triangle),
        ]
        for mark, shape_class in cases:
            with self.subTest(mark=mark):
                self.assertIs(type(create_shape(mark)), shape_class)

    def test_80_or_higher_is_a_green_circle(self):
        _, out, _ = run("80", EMAIL)
        self.assertIn(GREEN, out)
        self.assertNotIn(AMBER, out)
        self.assertNotIn(RED, out)

    def test_50_to_below_80_is_an_amber_square(self):
        _, out, _ = run("50", EMAIL)
        self.assertIn(AMBER, out)
        self.assertNotIn(GREEN, out)
        self.assertNotIn(RED, out)

    def test_below_50_is_a_red_triangle(self):
        _, out, _ = run("49.99", EMAIL)
        self.assertIn(RED, out)
        self.assertNotIn(GREEN, out)
        self.assertNotIn(AMBER, out)


class TestUserRequirements(unittest.TestCase):
    """Section 6: functional requirements UR-01 to UR-14."""

    def test_ur01_ur02_user_can_enter_a_mark_and_an_email_address(self):
        code, _, _ = run("65", EMAIL)
        self.assertEqual(code, 0)

    def test_ur03_mark_and_email_are_submitted_together_as_one_request(self):
        for args in ([], ["65"]):
            with self.subTest(args=args):
                with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
                    main(args)
                self.assertEqual(raised.exception.code, 2)

    def test_ur04_mark_is_evaluated_against_the_bands(self):
        for mark, colour in [("95", GREEN), ("65", AMBER), ("20", RED)]:
            with self.subTest(mark=mark):
                _, out, _ = run(mark, EMAIL)
                self.assertIn(colour, out)

    def test_ur05_80_or_higher_produces_a_green_circle(self):
        self.assertIsInstance(create_shape(80), Circle)
        self.assertEqual(Circle.colour, GREEN)

    def test_ur06_50_to_below_80_produces_an_amber_square(self):
        self.assertIsInstance(create_shape(79.9), Square)
        self.assertEqual(Square.colour, AMBER)

    def test_ur07_below_50_produces_a_red_triangle(self):
        self.assertIsInstance(create_shape(49.9), Triangle)
        self.assertEqual(Triangle.colour, RED)

    def test_ur08_all_shapes_share_behaviour_from_the_base_shape(self):
        for shape_class in (Circle, Square, Triangle):
            with self.subTest(shape=shape_class.__name__):
                self.assertTrue(issubclass(shape_class, Shape))
                # draw and notify are inherited, so the CLI treats every shape the same way
                self.assertIs(shape_class.draw, Shape.draw)
                self.assertIs(shape_class.notify, Shape.notify)

    def test_ur09_selected_shape_is_drawn_on_the_cli(self):
        for shape_class, mark in [(Circle, "90"), (Square, "60"), (Triangle, "10")]:
            with self.subTest(shape=shape_class.__name__):
                _, out, _ = run(mark, EMAIL)
                for row in shape_class.rows:
                    self.assertIn(row, out)
                self.assertIn("*", out)

    def test_ur10_shapes_differ_by_form_and_by_colour(self):
        shape_classes = (Circle, Square, Triangle)
        self.assertEqual(len({c.rows for c in shape_classes}), 3)
        self.assertEqual(len({c.colour for c in shape_classes}), 3)

    def test_ur12_notification_email_goes_to_the_address_entered(self):
        _, out, _ = run("90", "parent@school.org")
        self.assertIn("[MOCK EMAIL]", out)
        self.assertIn("To: parent@school.org", out)

    def test_ur13_email_is_built_from_the_shapes_template(self):
        with patch.object(Circle, "email_template", "Custom text for {email}"):
            _, out, _ = run("90", EMAIL)
        self.assertIn(f"Custom text for {EMAIL}", out)

    def test_ur13_template_wording_differs_for_distinction_pass_and_failure(self):
        self.assertIn("Distinction", Circle.email_template)
        self.assertIn("Pass", Square.email_template)
        self.assertIn("Fail", Triangle.email_template)
        templates = {c.email_template for c in (Circle, Square, Triangle)}
        self.assertEqual(len(templates), 3)

    def test_ur14_notification_is_sent_whichever_band_the_mark_falls_in(self):
        for mark in ("100", "80", "79", "50", "49", "0"):
            with self.subTest(mark=mark):
                _, out, _ = run(mark, EMAIL)
                self.assertIn("[MOCK EMAIL]", out)
                self.assertIn(EMAIL, out)


class TestNonFunctionalRequirements(unittest.TestCase):
    """Section 7: NFR-02, NFR-03, NFR-05."""

    def assert_failed_to_generate(self, *args):
        code, out, err = run(*args)
        self.assertEqual(code, 1)
        self.assertIn("Failed to generate", err)
        self.assertEqual(out, "")  # nothing drawn and no email sent

    def test_nfr02_marks_outside_0_to_100_are_rejected_with_a_clear_message(self):
        for mark in ("-1", "100.01", "101", "abc", "", "nan", "inf"):
            with self.subTest(mark=mark):
                self.assert_failed_to_generate(mark, EMAIL)

    def test_nfr03_invalid_email_addresses_are_rejected(self):
        for email in ("plain", "a@b", "@b.com", "a b@c.com", "a@@b.com", ""):
            with self.subTest(email=email):
                self.assert_failed_to_generate("75", email)

    def test_nfr05_email_address_is_not_retained_by_the_shape(self):
        shape = create_shape(90)
        with redirect_stdout(io.StringIO()):
            shape.notify(EMAIL)
        self.assertNotIn(EMAIL, repr(vars(shape)))
        self.assertNotIn(EMAIL, repr(vars(Shape)))


class TestAgreedBehaviour(unittest.TestCase):
    """Section 4 journey, section 8 assumptions and the answered open questions."""

    def test_journey_shape_is_drawn_before_the_email_is_sent(self):
        code, out, _ = run("90", EMAIL)
        self.assertEqual(code, 0)
        self.assertLess(out.index("*"), out.index("[MOCK EMAIL]"))

    def test_mark_is_a_percentage_and_decimals_are_accepted(self):
        code, _, _ = run("79.5", EMAIL)
        self.assertEqual(code, 0)

    def test_one_mark_and_one_email_per_request(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
            main(["90", EMAIL, "extra@example.com"])
        self.assertEqual(raised.exception.code, 2)

    def test_email_can_belong_to_anyone_not_only_the_learner(self):
        for email in ("learner@example.com", "parent@school.org", "teacher@uni.ac.za"):
            with self.subTest(email=email):
                code, out, _ = run("90", email)
                self.assertEqual(code, 0)
                self.assertIn(email, out)

    def test_failed_email_send_shows_the_failed_to_generate_error(self):
        with patch.object(Shape, "notify", side_effect=OSError("mail server down")):
            code, _, err = run("90", EMAIL)
        self.assertEqual(code, 1)
        self.assertIn("Failed to generate", err)


if __name__ == "__main__":
    unittest.main()
