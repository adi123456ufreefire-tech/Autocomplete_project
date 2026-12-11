
class MaxHeap:
    def __init__(self):
        self.heap = []

    def is_higher(self, a, b):
        if a[0] != b[0]:
            return a[0] > b[0]

        return a[1] < b[1]

    def push(self, item):
        self.heap.append(item)
        index = len(self.heap) - 1

        while index > 0:
            parent = (index - 1) // 2

            if self.is_higher(
                self.heap[index], self.heap[parent]
            ):
                self.heap[index], self.heap[parent] = (
                    self.heap[parent], self.heap[index]
                )
                index = parent
            else:
                break

    def pop(self):
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        maximum = self.heap[0]
        self.heap[0] = self.heap.pop()

        index = 0
        size = len(self.heap)

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index

            if left < size and self.is_higher(
                self.heap[left], self.heap[largest]
            ):
                largest = left

            if right < size and self.is_higher(
                self.heap[right], self.heap[largest]
            ):
                largest = right

            if largest == index:
                break

            self.heap[index], self.heap[largest] = (
                self.heap[largest], self.heap[index]
            )

            index = largest

        return maximum

    def get_top_k(self, items, k=5):
        self.heap = []

        for item in items:
            self.push(item)

        results = []

        for _ in range(min(k, len(self.heap))):
            results.append(self.pop())

        return results
