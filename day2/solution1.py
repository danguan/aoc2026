#! /usr/bin/python3.15
import csv


class Solution(object):
    def __init__(self, filename):
        self.filename = filename
        self.waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    def solve(self):
        with open(self.filename) as f:
            csv_reader = csv.reader(f)
            res = 0
            curr_waypoint_val = 0

            for row in csv_reader:
                for c in row[0]:
                    new_waypoint_val = self.waypoints[c]
                    
                    if new_waypoint_val > curr_waypoint_val:
                        res += new_waypoint_val - curr_waypoint_val
                    else:
                        res += new_waypoint_val + 6 - curr_waypoint_val

                    curr_waypoint_val = new_waypoint_val

            print(res)


if __name__ == "__main__":
    sol = Solution("input.csv")
    sol.solve()
