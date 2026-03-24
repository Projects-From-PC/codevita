import sys

def solve():
    try:
        n = int(sys.stdin.readline())
        orders = []

        # Read all orders
        for _ in range(n):
            arrival, pack_time, vip = map(int, sys.stdin.readline().split())
            orders.append((arrival, pack_time, vip))

        # Sort orders by priority: VIP first (-vip), then arrival, then packing time
        orders.sort(key=lambda x: (-x[2], x[0], x[1]))

        events = []  # (time, +1 for sitting, -1 for leaving)
        counter_free_time = 0

        for arrival, pack_time, vip in orders:
            start_time = max(arrival, counter_free_time)
            finish_time = start_time + pack_time

            # Add events: arrival -> sits, finish -> leaves
            events.append((arrival, 1))
            events.append((finish_time, -1))
            counter_free_time = finish_time

        # Sweep line to find max chairs needed
        events.sort()
        current_chairs = 0
        max_chairs = 0

        for _, change in events:
            current_chairs += change
            if current_chairs > max_chairs:
                max_chairs = current_chairs

        print(max_chairs)

    except Exception:
        pass

solve()
import sys

def solve():
    try:
        n = int(sys.stdin.readline())
        orders = []

        # Read all orders
        for _ in range(n):
            arrival, pack_time, vip = map(int, sys.stdin.readline().split())
            orders.append((arrival, pack_time, vip))

        # Sort orders by priority: VIP first (-vip), then arrival, then packing time
        orders.sort(key=lambda x: (-x[2], x[0], x[1]))

        events = []  # (time, +1 for sitting, -1 for leaving)
        counter_free_time = 0

        for arrival, pack_time, vip in orders:
            start_time = max(arrival, counter_free_time)
            finish_time = start_time + pack_time

            # Add events: arrival -> sits, finish -> leaves
            events.append((arrival, 1))
            events.append((finish_time, -1))
            counter_free_time = finish_time

        # Sweep line to find max chairs needed
        events.sort()
        current_chairs = 0
        max_chairs = 0

        for _, change in events:
            current_chairs += change
            if current_chairs > max_chairs:
                max_chairs = current_chairs

        print(max_chairs)

    except Exception:
        pass

solve()
import sys

def solve():
    try:
        n = int(sys.stdin.readline())
        orders = []

        # Read all orders
        for _ in range(n):
            arrival, pack_time, vip = map(int, sys.stdin.readline().split())
            orders.append((arrival, pack_time, vip))

        # Sort orders by priority: VIP first (-vip), then arrival, then packing time
        orders.sort(key=lambda x: (-x[2], x[0], x[1]))

        events = []  # (time, +1 for sitting, -1 for leaving)
        counter_free_time = 0

        for arrival, pack_time, vip in orders:
            start_time = max(arrival, counter_free_time)
            finish_time = start_time + pack_time

            # Add events: arrival -> sits, finish -> leaves
            events.append((arrival, 1))
            events.append((finish_time, -1))
            counter_free_time = finish_time

        # Sweep line to find max chairs needed
        events.sort()
        current_chairs = 0
        max_chairs = 0

        for _, change in events:
            current_chairs += change
            if current_chairs > max_chairs:
                max_chairs = current_chairs

        print(max_chairs)

    except Exception:
        pass

solve()
