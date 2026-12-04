#!/usr/bin/python3
"""Rename the state with ID 2 to New Mexico."""
import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Update state 2 and persist the change."""
    url = URL.create(
        "mysql+mysqldb", username=sys.argv[1], password=sys.argv[2],
        host="localhost", port=3306, database=sys.argv[3],
    )
    engine = create_engine(url)
    with Session(engine) as session:
        state = session.get(State, 2)
        if state is not None:
            state.name = "New Mexico"
            session.commit()


if __name__ == "__main__":
    main()
