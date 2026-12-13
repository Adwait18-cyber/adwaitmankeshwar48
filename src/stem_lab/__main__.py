"""Command-line interface for Student STEM Lab."""

import argparse

from .solvers import convert_speed, quadratic_roots, solve_projectile


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="stem-lab",
        description="Small mathematics and physics learning tools.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    quadratic = commands.add_parser("quadratic", help="solve ax^2 + bx + c = 0")
    quadratic.add_argument("a", type=float)
    quadratic.add_argument("b", type=float)
    quadratic.add_argument("c", type=float)

    projectile = commands.add_parser(
        "projectile", help="calculate ideal projectile motion"
    )
    projectile.add_argument("speed", type=float, help="launch speed in m/s")
    projectile.add_argument("angle", type=float, help="launch angle in degrees")
    projectile.add_argument(
        "--gravity", type=float, default=9.80665, help="gravity in m/s^2"
    )

    converter = commands.add_parser("convert-speed", help="convert speed units")
    converter.add_argument("value", type=float)
    converter.add_argument("--to", choices=("kmh", "ms"), required=True)

    return parser


def main() -> None:
    args = build_parser().parse_args()

    try:
        if args.command == "quadratic":
            first, second = quadratic_roots(args.a, args.b, args.c)
            print(f"Root 1: {first}")
            print(f"Root 2: {second}")
        elif args.command == "projectile":
            result = solve_projectile(args.speed, args.angle, args.gravity)
            print(f"Time of flight: {result.time_of_flight_s:.4f} s")
            print(f"Maximum height: {result.maximum_height_m:.4f} m")
            print(f"Horizontal range: {result.horizontal_range_m:.4f} m")
        elif args.command == "convert-speed":
            converted = convert_speed(args.value, args.to)
            unit = "km/h" if args.to == "kmh" else "m/s"
            print(f"{converted:.4f} {unit}")
    except ValueError as error:
        raise SystemExit(f"Input error: {error}") from error


if __name__ == "__main__":
    main()
