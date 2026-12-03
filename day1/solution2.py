#! /usr/bin/python3.15
import csv
from collections import defaultdict
from heapq import heapify, heappop


class Solution(object):
    def __init__(self, filename):
        self.filename = filename
        self.id_counts = defaultdict(int)
        self.top_ids_count = 3

    def solve(self):
        with open(self.filename) as f:
            csv_reader = csv.reader(f)

            for row in csv_reader:
                self.id_counts[int(row[0])] += 1

            id_counts = [(self.id_counts[id], id) for id in self.id_counts]

            heapify(id_counts)

            res = 1

            for _ in range(self.top_ids_count):
                _, curr_min_id = heappop(id_counts)
                res *= curr_min_id

            print(res)


if __name__ == "__main__":
    sol = Solution("input.csv")
    sol.solve()
