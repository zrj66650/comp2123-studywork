from typing import List, Tuple
import heapq

def across_desert(journey_log: List[Tuple[int, int]]) -> int | None:
    """
    Determine the minimum Restoration Liability Cost (RLC) required to reach Zone X.

    journey_log (List[Tuple[int, int]]):
        A list of (position, supplies) pairs representing the checkpoints.
        - The first checkpoint is (0, initial_supplies)
        - The last checkpoint is the destination Zone X
        - journey_log is sorted by position in ascending order

    Returns int | None:
        - The minimum number of outposts opened (RLC cost),
        - or None if Zone X cannot be reached.
    """
    # Invalid input
    if not journey_log:
        return None

    # Use negative values to form max-heap
    heap = []

    # Initialize variables
    current_pos = 0
    supplies = 0
    rlc = 0

    for i, (pos, supply) in enumerate(journey_log):
        # Distance from previous checkpoint
        distance = pos - current_pos
        supplies -= distance

        # If we don't have enough supplies to reach this checkpoint
        while supplies < 0 and heap:
            supplies += -heapq.heappop(heap)
            rlc += 1

        # Detection failure scenarios
        if supplies < 0:
            return None

        # Update current content
        current_pos = pos
        heapq.heappush(heap, -supply)

        # Special case
        if i == 0:
            supplies += supply
            rlc += 1
            heapq.heappop(heap)

    return rlc