#!/usr/bin/python3
"""List cities with their states in ascending city ID order."""
import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State
from model_city import City


def main():
    """Connect to MySQL and print each city with its state name."""
    username, password, database = sys.argv[1:]
    url = URL.create("mysql+mysqldb", username=username, password=password,
                     host="localhost", port=3306, database=database)
    engine = create_engine(url)

    with Session(engine) as session:
        cities = (session.query(State.name, City.id, City.name)
                  .select_from(City).join(State).order_by(City.id))
        for state_name, city_id, city_name in cities:
            print(f"{state_name}: ({city_id}) {city_name}")


if __name__ == "__main__":
    main()
