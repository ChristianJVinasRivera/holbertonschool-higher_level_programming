#!/usr/bin/python3
"""Print the first state by ID using SQLAlchemy."""
import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Fetch the first state and print it, or Nothing if there are no rows."""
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
        state = session.query(State).order_by(State.id).first()
        print("Nothing" if state is None else f"{state.id}: {state.name}")


if __name__ == "__main__":
    main()
