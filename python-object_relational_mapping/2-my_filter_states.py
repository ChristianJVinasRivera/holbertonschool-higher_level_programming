#!/usr/bin/python3
"""List states whose name exactly matches the supplied name."""
import sys

import MySQLdb


if __name__ == "__main__":
    connection = MySQLdb.connect(
        host="localhost", port=3306, user=sys.argv[1],
        passwd=sys.argv[2], db=sys.argv[3]
    )
    try:
        with connection.cursor() as cursor:
            query = (
                "SELECT * FROM {} WHERE CAST(name AS BINARY) = %s "
                "ORDER BY states.id ASC"
            ).format("states")
            cursor.execute(query, (sys.argv[4],))
            for state in cursor.fetchall():
                print(state)
    finally:
        connection.close()
