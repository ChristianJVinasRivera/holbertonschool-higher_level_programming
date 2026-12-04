#!/usr/bin/python3
"""List all states from a MySQL database using SQLAlchemy."""
import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Connect to MySQL and print each state in ascending ID order."""
    username, password, database = sys.argv[1:]
    url = URL.create(
        "mysql+mysqldb", username=username, password=password,
        host="localhost", port=3306, database=database,
    )
    engine = create_engine(url)
    with Session(engine) as session:
        for state in session.query(State).order_by(State.id):
            print(f"{state.id}: {state.name}")


if __name__ == "__main__":
    main()
