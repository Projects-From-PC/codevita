#MAX MATCH PROBLEM
import math
def get_polygon_properties(coords):
    n = len(coords)
    if n < 3:
        return 0.0, 0.0
    area = 0.0
    perimeter = 0.0
    shoelace_sum = 0.0
    for i in range(n):
        p1 = coords[i]
        p2 = coords[(i + 1) % n]
        length = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
        perimeter += length
        shoelace_sum += (p1[0] * p2[1]) - (p2[0] * p1[1])
    area = abs(shoelace_sum) / 2.0
    return area, perimeter

def solve():
    try:
        n = int(input())
        coords = [list(map(float, input().split())) for _ in range(n)]
        min_len = float('inf')
        for i in range(n):
            p1 = coords[i]
            p2 = coords[(i + 1) % n]
            length = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
            if length < min_len:
                min_len = length
        max_h_possible = max(0.0, (min_len - 0.1) / 2.0)
        if max_h_possible < 0.1:
            print(f"0.00")
            return
        area_0, perim_0 = get_polygon_properties(coords)
        if area_0 == 0.0:
            print(f"0.00")
            return
        max_volume = 0.0
        best_h = 0.0
        num_steps = int(max_h_possible / 0.1)
        for i in range(1, num_steps + 1):
            h = round(i * 0.1, 1)
            base_area = area_0 - (perim_0 * h) + (4 * h * h)
            if base_area <= 0:
                continue
            volume = base_area * h
            if volume > max_volume:
                max_volume = volume
                best_h = h
        print(f"{max_volume:.2f}")
        #print(f"{best_h:.1f}")
    except EOFError:
        pass
    except Exception:
        pass

solve()