from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    if k <= 0:
        raise ValueError("k must be greater than 0")

    if low > high:
        return 0

    first = -(-low // k) * k
    last = (high // k) * k

    if first > last:
        return 0

    count = (last - first) // k + 1

    return count * (first + last) // 2

def find_balance_point(weights: list[int]) -> int:
    total = sum(weights)
    left_sum = 0

    for i, value in enumerate(weights):
        right_sum = total - left_sum - value

        if left_sum == right_sum:
            return i

        left_sum += value

    return -1


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    if len(slots) < 2:
        return False

    sorted_slots = sorted(slots)

    previous_end = sorted_slots[0][1]

    for start, end in sorted_slots[1:]:
        if start < previous_end:
            return True

        previous_end = max(previous_end, end)

    return False