#!/home/lrcom/data_upskilling/upskilling_fastapi/.venv/bin/python3
# pylint: disable="missing-module-docstring"
# pylint: disable="too-few-public-methods"

import sys
from datetime import date

import numpy as np


class VisitSensor:
    """
    blablabla
    """

    def __init__(self, agv_visit: int, std_visit: int) -> None:
        """
        Initialize sensor
        """
        self.agv_visit = agv_visit
        self.std_visit = std_visit

    def simulate_visit(self, businesse_date: date) -> int:
        """
        blablabla
        """

        np.random.seed(seed=businesse_date.toordinal())

        week_day = businesse_date.weekday()

        visit = np.random.normal(self.agv_visit, self.std_visit)
        if week_day == 2:
            visit *= 1.10
        if week_day == 4:
            visit *= 1.25
        if week_day == 5:
            visit *= 1.35

        if week_day == 6:
            visit = -1

        return np.floor(visit)


if __name__ == "__main__":
    print(sys.argv)
    if len(sys.argv) > 1:
        year, month, day = [int(i) for i in sys.argv[1].split("-")]
    else:
        year, month, day = 2026, 12, 1
    query_date = date(year, month, day)
    capteur = VisitSensor(agv_visit=1_500, std_visit=150)
    print(capteur.simulate_visit(query_date))
