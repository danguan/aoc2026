#! /usr/bin/python3.15
import csv


class Solution(object):
    def __init__(self, filename):
        self.filename = filename
        self.waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
        self.instruction_counts = [0 for _ in range(len(self.waypoints))]

    def solve(self):
        with open(self.filename) as f:
            csv_reader = csv.reader(f)
            
            for row in csv_reader:
                for c in row[0]:
                    self.instruction_counts[self.waypoints[c]] += 1

            # Start with 0 and work backwards, to greedily find the furthest
            # distance.
            res = self.instruction_counts[0] * len(self.waypoints)
            # Initialize pos to 6 to allow accurate subtraction at start of
            # moving to next instruction number.
            curr_pos = 6

            for inst in (range(len(self.instruction_counts) - 1, 0, -1)):
                if self.instruction_counts[inst] > 0:
                    # Initial move to next inst distance
                    res -= curr_pos - inst
                    res += self.instruction_counts[inst] * 6
                    curr_pos = inst

            print(res)


if __name__ == "__main__":
    sol = Solution("input.csv")
    sol.solve()
