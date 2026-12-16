import argparse
import sys

from shape_factory import create_shape
from validation import check_email, parse_mark


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Draw a shape for a learner's mark and send a mock email."
    )
    parser.add_argument("mark", help="mark as a percentage, 0 to 100")
    parser.add_argument("email", help="notification email address")
    args = parser.parse_args(argv)

    try:
        mark = parse_mark(args.mark)
        check_email(args.email)
        shape = create_shape(mark)
        shape.draw()
        shape.notify(args.email)
    except (ValueError, OSError) as error:  # OSError covers a failed email send
        print(f"Failed to generate: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
