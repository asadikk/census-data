
class HeapItem[T]:
    def __init__(self, priority: float, data: T) -> None:
        self.data = data
        self.priority = priority
    
    def get_priority(self) -> float:
        return self.priority
    
    def __repr__(self) -> str:
        return f"HeapItem(priority={self.priority}, data={self.data})"
    
class Heap[T]:
    def __init__(self) -> None:
        self.data: list[HeapItem[T]] = []

    def get_length(self) -> int:
        return len(self.data)
    
    def is_empty(self) -> bool:
        return self.get_length() == 0
    
    def insert(self, item: HeapItem[T]) -> None:
        self.data.append(item)
        self.percolate_up(self.get_length() - 1)

    def remove(self) -> HeapItem[T]:
        if self.get_length() == 0:
            raise IndexError("Removing from an empty queue")
        
        self.swap(0, -1)
        root = self.data.pop()
        self.percolate_down(0)
        return root

    def swap(self, a:int, b:int) -> None:
        self.data[a], self.data[b] = self.data[b], self.data[a]
        
    def percolate_up(self, index: int) -> None:
        while index > 0:
            parent_index = (index - 1) // 2

            item = self.data[index]
            parent = self.data[parent_index]

            if item.get_priority() <= parent.get_priority():
                return

            self.swap(index, parent_index)
            index = parent_index

    def percolate_down(self, index: int, heap_size: int = -1) -> None:
        if heap_size == -1:
            heap_size = self.get_length()

        while True:
            left_index = 2 * index + 1
            right_index = 2 * index + 2

            if left_index >= heap_size:
                return

            larger_child_index = left_index

            if right_index < heap_size:
                left_priority = self.data[left_index].get_priority()
                right_priority = self.data[right_index].get_priority()

                if right_priority > left_priority:
                    larger_child_index = right_index

            item = self.data[index]
            larger_child = self.data[larger_child_index]

            if item.get_priority() >= larger_child.get_priority():
                return

            self.swap(index, larger_child_index)
            index = larger_child_index
