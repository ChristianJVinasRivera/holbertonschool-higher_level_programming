#!/usr/bin/python3
"""Delete states whose names contain the letter a."""
import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Remove matching states and commit the changes."""
    engine = create_engine(URL.create(
        "mysql+mysqldb", username=sys.argv[1], password=sys.argv[2],
        host="localhost", port=3306, database=sys.argv[3]
    ))
    with Session(engine) as session:
        for state in session.query(State).filter(State.name.like("%a%")):
            session.delete(state)
        session.commit()


if __name__ == "__main__":
    main()
