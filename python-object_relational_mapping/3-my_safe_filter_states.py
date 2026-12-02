#!/usr/bin/python3
"""List states matching the supplied name using a parameterized query."""
import sys

import MySQLdb


def main():
    """Print matching state rows in ascending ID order."""
    user, password, database, name = sys.argv[1:]
    connection = MySQLdb.connect(
      host="localhost", port=3306, user=user, passwd=password, db=database
    )
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM states WHERE BINARY name = %s ORDER BY id ASC",
                (name,),
            )
            for row in cursor.fetchall():
                print(row)
    finally:
        connection.close()


if __name__ == "__main__":
    main()
