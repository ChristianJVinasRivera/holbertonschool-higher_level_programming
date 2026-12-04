#!/usr/bin/python3
"""Find a state by name and print its ID."""
from sys import argv

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Look up the requested state using the ORM."""
    url = URL.create(
        "mysql+mysqldb", username=argv[1], password=argv[2],
        host="localhost", port=3306, database=argv[3],
    )
    engine = create_engine(url)
    with Session(engine) as session:
        state = session.query(State).filter(State.name == argv[4]).first()
        print(state.id if state is not None else "Not found")


if __name__ == "__main__":
    main()
