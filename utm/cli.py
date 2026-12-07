#!/usr/bin/env python

import argparse
import utm

def main():
    parser = argparse.ArgumentParser(description='Bidirectional UTM-WGS84 converter for python')
    subparsers = parser.add_subparsers(dest='command', required=True)

    parser_latlon = subparsers.add_parser('latlon', help='Convert a latitude/longitude pair WGS84 to UTM')
    parser_latlon.add_argument('latitude', type=float, help='Latitude of the WGS84 coordinate')
    parser_latlon.add_argument('longitude', type=float, help='Longitude of the WGS84 coordinate')

    parser_utm = subparsers.add_parser('utm', help='Convert a UTM coordinate to WGS84')
    parser_utm.add_argument('easting', type=int, help='Easting component of the UTM coordinate')
    parser_utm.add_argument('northing', type=int, help='Northing component of the UTM coordinate')
    parser_utm.add_argument('zone_number', type=int, help='Zone number of the UTM coordinate')
    parser_utm.add_argument('zone_letter', help='Zone letter of the UTM coordinate')

    args = parser.parse_args()

    if args.command == 'latlon':
        coordinate = utm.from_latlon(
            args.latitude,
            args.longitude,
        )
    elif args.command == 'utm':
        coordinate = utm.to_latlon(
            args.easting,
            args.northing,
            args.zone_number,
            args.zone_letter,
        )

    print(','.join(str(component) for component in coordinate))


if __name__ == '__main__':
    main()
