#!/usr/bin/python3
"""Add Louisiana to the states table and print its ID."""
import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Insert Louisiana and report the generated primary key."""
    engine = create_engine(URL.create(
        'mysql+mysqldb', username=sys.argv[1], password=sys.argv[2],
        host='localhost', port=3306, database=sys.argv[3],
    ))
    with Session(engine) as session:
        state = State(name='Louisiana')
        session.add(state)
        session.commit()
        print(state.id)


if __name__ == '__main__':
    main()
