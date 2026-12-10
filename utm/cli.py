#!/usr/bin/env python

import argparse

import utm


def main():
    parser = setup_arg_parser()
    args = parser.parse_args()

    if args.command == "latlon":
        force_northern = (
            True if args.force_northern else False if args.force_southern else None
        )

        coordinate = utm.from_latlon(
            args.latitude,
            args.longitude,
            force_zone_number=args.force_zone_number,
            force_zone_letter=args.force_zone_letter,
            force_northern=force_northern,
        )
    elif args.command == "utm":
        northern = True if args.northern else False if args.southern else None

        coordinate = utm.to_latlon(
            args.easting,
            args.northing,
            args.zone_number,
            args.zone_letter,
            northern=northern,
            strict=args.strict,
        )

    print(",".join(str(component) for component in coordinate))


def setup_arg_parser():
    parser = argparse.ArgumentParser(
        description="Bidirectional UTM-WGS84 converter for python",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    parser_latlon = subparsers.add_parser(
        "latlon",
        help="Convert a latitude/longitude pair WGS84 to UTM",
    )
    parser_latlon.add_argument(
        "latitude",
        type=float,
        help="Latitude of the WGS84 coordinate",
    )
    parser_latlon.add_argument(
        "longitude",
        type=float,
        help="Longitude of the WGS84 coordinate",
    )
    parser_latlon.add_argument(
        "--force-zone-number",
        "-n",
        type=int,
        metavar="zone_number",
        help="Force zone number",
    )
    latlon_northing_group = parser_latlon.add_mutually_exclusive_group()
    latlon_northing_group.add_argument(
        "--force-zone-letter",
        "-l",
        type=str,
        metavar="zone_letter",
        help="Force zone letter",
    )
    latlon_northing_group.add_argument(
        "--force-northern",
        "-N",
        action="store_true",
        help="Force Northern hemisphere",
    )
    latlon_northing_group.add_argument(
        "--force-southern",
        "-S",
        action="store_true",
        help="Force Southern hemisphere",
    )

    parser_utm = subparsers.add_parser(
        "utm",
        help="Convert a UTM coordinate to WGS84",
    )
    parser_utm.add_argument(
        "easting",
        type=float,
        help="Easting component of the UTM coordinate",
    )
    parser_utm.add_argument(
        "northing",
        type=float,
        help="Northing component of the UTM coordinate",
    )
    parser_utm.add_argument(
        "zone_number",
        type=int,
        help="Zone number of the UTM coordinate",
    )
    utm_northing_group = parser_utm.add_mutually_exclusive_group(required=True)
    utm_northing_group.add_argument(
        "zone_letter",
        type=str,
        nargs="?",
        help="Zone letter of the UTM coordinate",
    )
    utm_northing_group.add_argument(
        "--northern",
        "-N",
        action="store_true",
        help="Use Northern hemisphere (instead of zone letter)",
    )
    utm_northing_group.add_argument(
        "--southern",
        "-S",
        action="store_true",
        help="Use Southern hemisphere (instead of zone letter)",
    )
    parser_utm.add_argument(
        "--strict",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Raise an error if outside of bounds (default: True)",
    )

    return parser


if __name__ == "__main__":
    main()
