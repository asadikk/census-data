import csv
import math
from heap import Heap, HeapItem


class Apportionment:
    def __init__(self) -> None:
        self.populations: dict[str, int] = {}
        self.seats: dict[str, int] = {}
        self.heap: Heap[str] = Heap()

    def load_data(self, path: str) -> None:
        populations: dict[str, int] = {}

        with open(path, newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                #if row["STATENUM"] == "X":
                    #continue

                state = row["NAME"]
                population = int(row["CENSUS_POP_EST"])
                populations[state] = population

        self.populations = populations

    def run_huntington_hill(self, total_seats: int) -> None:
        self.seats = {}
        self.heap = Heap()

        for state, population in self.populations.items():
            self.seats[state] = 1
            priority = population / math.sqrt(2)
            self.heap.insert(HeapItem(priority, state))

        remaining_seats = total_seats - len(self.populations)

        while remaining_seats > 0:
            winner = self.heap.remove()
            state = winner.data
            self.seats[state] += 1
            remaining_seats -= 1

            current_seats = self.seats[state]
            next_priority = self.populations[state] / math.sqrt(
                current_seats * (current_seats + 1)
            )
            self.heap.insert(HeapItem(next_priority, state))

        sorted_states = sorted(self.seats, key=self.seats.__getitem__, reverse=True)
        for state in sorted_states:
            print(f"{state}: {self.seats[state]}")


def main() -> None:
    apportionment = Apportionment()
    apportionment.load_data("census-population-2010.csv")
    apportionment.run_huntington_hill(435)


if __name__ == "__main__":
    main()
