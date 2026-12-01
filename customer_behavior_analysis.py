from typing import List

def user_behaviour_analysis(events: List[str], target_pattern: List[str]) -> int:
    """
    Count how many times the target behaviour pattern appears in the event log.
    A valid behavioural trace matches the target pattern in order but not necessarily contiguously.

    Requirements:
    - target_pattern length is exactly 3.
    - The match must respect the order of actions in target_pattern.
      Example: target_pattern = ["search", "view", "buy"]
      Valid trace: events[i] == "search", events[j] == "view", events[k] == "buy" with i < j < k
    - Divide and Conquer approach must be used to solve this problem.
    - Return the total number of valid traces in the events list.

    Parameters:
    events (List[str]):  log of user interaction events.
    target_pattern (List[str]): Behaviour pattern of interest (length[target_pattern] == 3).

    Returns:
    int: Total number of valid behavioural traces detected.
    """
    a, b, c = target_pattern
    n = len(events)

    # Base case
    if n < 3:
        return 0

    # Divide
    mid = n // 2
    left = events[:mid]
    right = events[mid:]

    # Conquer
    left_count = user_behaviour_analysis(left, target_pattern)
    right_count = user_behaviour_analysis(right, target_pattern)

    # Combine
    cross_count = 0
    
    if a == b:
        left_a = 0
        for e in left:
            if e == a:
                left_a += 1
        left_ab = sum(range(1, left_a))
    else:
        left_a = 0
        left_ab = 0
        for e in left:
            if e == a:
                left_a += 1
            elif e == b:
                left_ab += left_a

    if b == c:
        left_c = 0
        for e in left:
            if e == c:
                left_c += 1
        left_bc = sum(range(1, left_c))
    else:
        right_c = 0
        right_bc = 0
        right_b = 0
        for e in right:
            if e == b:
                right_b += 1
            elif e == c:
                right_c += 1
                right_bc += right_b

    # b in right
    cross_count += left_a * right_bc
    # b in left
    cross_count += left_ab * right_c

    return left_count + right_count + cross_count