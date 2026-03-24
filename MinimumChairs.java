import java.util.*;

class Order {
    int arrival, packing, vip, index;
    public Order(int arrival, int packing, int vip, int index) {
        this.arrival = arrival;
        this.packing = packing;
        this.vip = vip;
        this.index = index;
    }
}

public class MinimumChairs {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        List<Order> orders = new ArrayList<>();

        for (int i = 0; i < n; i++) {
            int a = sc.nextInt();
            int p = sc.nextInt();
            int v = sc.nextInt();
            orders.add(new Order(a, p, v, i));
        }

        // Sort by arrival time
        orders.sort(Comparator.comparingInt(o -> o.arrival));

        // Priority queue for who gets processed next
        PriorityQueue<Order> pq = new PriorityQueue<>((a, b) -> {
            if (b.vip != a.vip) return b.vip - a.vip;          // VIP first
            if (a.arrival != b.arrival) return a.arrival - b.arrival;
            if (a.packing != b.packing) return a.packing - b.packing;
            return a.index - b.index;
        });

        int time = 0, i = 0;
        List<int[]> intervals = new ArrayList<>();

        while (i < n || !pq.isEmpty()) {
            if (pq.isEmpty()) {
                // Jump to next arrival
                time = Math.max(time, orders.get(i).arrival);
            }

            // Add all who arrived by current time
            while (i < n && orders.get(i).arrival <= time) {
                pq.offer(orders.get(i++));
            }

            if (!pq.isEmpty()) {
                Order o = pq.poll();
                int start = Math.max(o.arrival, time);
                int end = start + o.packing;
                intervals.add(new int[]{o.arrival, end}); // sits from arrival till packing done
                time = end;
            }
        }

        // Count overlaps
        List<int[]> events = new ArrayList<>();
        for (int[] in : intervals) {
            events.add(new int[]{in[0], 1});  // sits
            events.add(new int[]{in[1], -1}); // leaves
        }

        // Sort events by time (leave before sit if same)
        events.sort((a, b) -> (a[0] == b[0]) ? a[1] - b[1] : a[0] - b[0]);

        int chairs = 0, maxChairs = 0;
        for (int[] e : events) {
            chairs += e[1];
            maxChairs = Math.max(maxChairs, chairs);
        }

        System.out.println(maxChairs);
        sc.close();
    }
}
