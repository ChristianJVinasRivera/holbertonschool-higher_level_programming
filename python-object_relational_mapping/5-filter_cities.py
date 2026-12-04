#!/usr/bin/python3
"""List cities for the state supplied on the command line."""
import sys

import MySQLdb


def main():
    """Print matching city names in ascending city ID order."""
    connection = MySQLdb.connect(
        host="localhost",
        port=3306,
        user=sys.argv[1],
        passwd=sys.argv[2],
        db=sys.argv[3],
    )
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT cities.name FROM cities "
                "JOIN states ON cities.state_id = states.id "
                "WHERE states.name = %s ORDER BY cities.id ASC",
                (sys.argv[4],),
            )
            print(", ".join(city[0] for city in cursor.fetchall()))
    finally:
        connection.close()


if __name__ == "__main__":
    main()
