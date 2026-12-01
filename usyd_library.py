from collections import deque, defaultdict
from typing import List, Tuple, Optional

class USYDLibrary:
    '''
    Students are allowed to create additional attributes, methods, or subclasses if they wish, 
    as long as the required interface and functionality are preserved.
    '''
    def __init__(self, shelf_capacity: int):
        """
        Initialize the library system with the given shelf capacity N.
        """
        if shelf_capacity < 0:
            raise ValueError("Shelf capacity cannot be negative")
        
        self.shelf_capacity = shelf_capacity
        
        #Use dict and deque to build initial values, including default settings
        self.total_copies: dict[str, int] = {}
        self.borrowed_count: dict[str, int] = defaultdict(int)
        self.borrowed_by: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
        self.reservations: dict[str, deque[str]] = defaultdict(deque)

        self.shelf: deque[str] = deque()
        self.shelf_set: set[str] = set()

    #Supplementary Help Methods
    def complement_book(self, book_id: str):
        if book_id not in self.total_copies:
            self.total_copies[book_id] = 0

    def rotate_book_to_front_of_shelf(self, book_id: str):
        if self.shelf_capacity == 0:
            return
        
        if book_id in self.shelf_set:
            self.shelf.remove(book_id)
            self.shelf.appendleft(book_id)
        else:
            self.shelf.appendleft(book_id)
            self.shelf_set.add(book_id)
            if len(self.shelf) > self.shelf_capacity:
                removed = self.shelf.pop()
                self.shelf_set.remove(removed)

    def attempt_reservations(self, book_id: str):
        self.complement_book(book_id)
        deque = self.reservations[book_id]

        while deque and self.is_available(book_id):
            student = deque.popleft()
            self.borrowed_by[book_id][student] += 1
            self.borrowed_count[book_id] += 1
            self.rotate_book_to_front_of_shelf(book_id)

    def add_books(self, add_list: list[tuple[str, int]]) -> None:
        """
        Increase stock for the given titles.
        Input: A list of (book_id, q), where q represents the number of copies to be added (q ≥ 0).
        Output: None.
        """
        for book_id, q in add_list:
            if q < 0:
                raise ValueError("q cannot be negative")
            
            self.complement_book(book_id)
            self.total_copies[book_id] += q

            if q > 0:
                self.attempt_reservations(book_id)

    def query_book_inventory(self) -> list[tuple[str, int]]:
        """
        Report current holdings per title.
        Input: None.
        Output: A list of (book_id, total_copies) for all known titles.
        """
        return [(name, self.total_copies[name]) for name in self.total_copies]

    def is_available(self, book_id: str) -> bool:
        """
        Determine whether one copy of a title can be lent now without violating policy.
        Input: book_id.
        Output: True if lending one copy at this moment is allowed, otherwise False.
        """
        self.complement_book(book_id)
        total = self.total_copies.get(book_id, 0)
        borrowed = self.borrowed_count.get(book_id, 0)
        return (total - borrowed) > 1

    def borrow_book(self, book_id: str, student_id: str) -> bool:
        """
        Request to borrow one copy of a title.
        Input: book_id, student_id.
        Output: True if the request is fulfilled immediately,
        otherwise False and put the reservation on hold.
        """
        self.complement_book(book_id)

        if self.is_available(book_id):
            self.borrowed_by[book_id][student_id] += 1
            self.borrowed_count[book_id] += 1
            self.rotate_book_to_front_of_shelf(book_id)
            return True
        else:
            self.reservations[book_id].append(student_id)
            return False

    def return_book(self, book_id: str, student_id: str) -> bool:
        """
        Request to return one copy of a title.
        Input: book_id, student_id.
        Output: True if the request is fulfilled,
        False otherwise
        """
        if book_id not in self.total_copies:
            return False
        if self.borrowed_by[book_id].get(student_id, 0) <= 0:
            return False

        self.borrowed_by[book_id][student_id] -= 1 #可能需要del
        self.borrowed_count[book_id] -= 1
        self.attempt_reservations(book_id)
        return True     

    def check_book_on_shelf(self, book_id: str) -> bool:
        """
        Determine whether a title is currently displayed on the shelf.
        Input: book_id.
        Output: True if the title is on the shelf; otherwise False.
        """
        return book_id in self.shelf_set

    def check_highest_priority_book_on_shelf(self):
        """
        Identify the title currently displayed in the front shelf position.
        Input: None.
        Output: The book_id at the highest-priority shelf position,
        or None if the shelf is empty.
        """
        if not self.shelf:
            return None

        return self.shelf[0]