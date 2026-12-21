"""Queue represented by a pseudo stack (represented by a list with pop and append)"""

from typing import Any


class Queue:
    """
    >>> queue = Queue()
    >>> queue.size()
    0
    >>> queue.put(10)
    >>> queue.put(20)
    >>> queue.put(30)
    >>> print(queue)
    <10, 20, 30>
    >>> queue.size()
    3
    >>> queue.get()
    10
    >>> print(queue)
    <20, 30>
    """

    def __init__(self) -> None:
        self.stack: list[Any] = []
        self.length = 0

    def __str__(self) -> str:
        """
        >>> print(Queue())
        <>
        >>> queue = Queue()
        >>> queue.put("a")
        >>> queue.put("b")
        >>> print(queue)
        <'a', 'b'>
        """
        printed = "<" + str(self.stack)[1:-1] + ">"
        return printed

    def put(self, item: Any) -> None:
        """
        Enqueues item at the back of the queue.

        >>> queue = Queue()
        >>> queue.put(1)
        >>> queue.put(2)
        >>> print(queue)
        <1, 2>
        >>> queue.size()
        2
        """
        self.stack.append(item)
        self.length = self.length + 1

    def get(self) -> Any:
        """
        Dequeues and returns the item at the front of the queue.

        >>> queue = Queue()
        >>> queue.put(1)
        >>> queue.put(2)
        >>> queue.put(3)
        >>> queue.get()
        1
        >>> queue.get()
        2
        >>> print(queue)
        <3>
        >>> queue.size()
        1
        >>> Queue().get()
        Traceback (most recent call last):
            ...
        IndexError: get from empty queue
        """
        if self.length == 0:
            raise IndexError("get from empty queue")
        self.rotate(1)
        dequeued = self.stack[self.length - 1]
        self.stack = self.stack[:-1]
        self.rotate(self.length - 1)
        self.length = self.length - 1
        return dequeued

    def rotate(self, rotation: int) -> None:
        """
        Rotates the queue rotation times: the front item moves to the back.

        >>> queue = Queue()
        >>> for item in [1, 2, 3]:
        ...     queue.put(item)
        >>> queue.rotate(1)
        >>> print(queue)
        <2, 3, 1>
        >>> queue.rotate(2)
        >>> print(queue)
        <1, 2, 3>
        >>> queue.rotate(0)
        >>> print(queue)
        <1, 2, 3>
        """
        for _ in range(rotation):
            temp = self.stack[0]
            self.stack = self.stack[1:]
            self.put(temp)
            self.length = self.length - 1

    def front(self) -> Any:
        """
        Returns the item at the front of the queue without removing it.

        >>> queue = Queue()
        >>> queue.put("x")
        >>> queue.put("y")
        >>> queue.front()
        'x'
        >>> print(queue)
        <'x', 'y'>
        >>> queue.size()
        2
        >>> Queue().front()
        Traceback (most recent call last):
            ...
        IndexError: get from empty queue
        """
        front = self.get()
        self.put(front)
        self.rotate(self.length - 1)
        return front

    def size(self) -> int:
        """
        Returns the number of items in the queue.

        >>> queue = Queue()
        >>> queue.size()
        0
        >>> queue.put(5)
        >>> queue.size()
        1
        """
        return self.length


if __name__ == "__main__":
    import doctest

    doctest.testmod()
