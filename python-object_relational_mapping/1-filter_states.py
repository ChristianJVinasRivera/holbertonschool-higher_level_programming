#!/usr/bin/python3
"""List states whose names start with an uppercase N."""
import sys

import MySQLdb


if __name__ == "__main__":
    connection = MySQLdb.connect(
        host="localhost", port=3306, user=sys.argv[1],
        passwd=sys.argv[2], db=sys.argv[3]
    )
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM states WHERE CAST(name AS BINARY) LIKE 'N%' "
                "ORDER BY states.id ASC"
            )
            for state in cursor.fetchall():
                print(state)
    finally:
        connection.close()
