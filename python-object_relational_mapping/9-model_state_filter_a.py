#!/usr/bin/python3
"""List states whose names contain the letter a."""
import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Query matching states and print them in ID order."""
    url = URL.create(
        "mysql+mysqldb",
        username=sys.argv[1],
        password=sys.argv[2],
        host="localhost",
        port=3306,
        database=sys.argv[3],
    )
    engine = create_engine(url)
    with Session(engine) as session:
        states = session.query(State).filter(State.name.like("%a%"))
        for state in states.order_by(State.id):
            print(f"{state.id}: {state.name}")


if __name__ == "__main__":
    main()
