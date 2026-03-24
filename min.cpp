#include <bits/stdc++.h>
using namespace std;

struct Order {
    int arrival, packing, vip, index;
};

// Proper strict ordering for priority_queue (top = highest priority)
struct Compare {
    bool operator()(const Order &a, const Order &b) const {
        if (a.vip != b.vip) return a.vip < b.vip;              // VIP first
        if (a.arrival != b.arrival) return a.arrival > b.arrival;  // earlier arrival first
        if (a.packing != b.packing) return a.packing > b.packing;  // shorter packing first
        return a.index > b.index;                              // lower index first
    }
};

int main() {
    int n;
    cin >> n;
    vector<Order> orders(n);

    for (int i = 0; i < n; i++)
        cin >> orders[i].arrival >> orders[i].packing >> orders[i].vip,
        orders[i].index = i;

    sort(orders.begin(), orders.end(),
         [](const Order &a, const Order &b) { return a.arrival < b.arrival; });

    priority_queue<Order, vector<Order>, Compare> pq;
    vector<pair<int, int>> intervals;
    int time = 0, i = 0;

    while (i < n || !pq.empty()) {
        if (pq.empty())
            time = max(time, orders[i].arrival);

        while (i < n && orders[i].arrival <= time)
            pq.push(orders[i++]);

        if (!pq.empty()) {
            Order o = pq.top();
            pq.pop();

            int start = max(time, o.arrival);
            int end = start + o.packing;
            intervals.push_back({o.arrival, end});
            time = end;
        }
    }

    // Overlap counting
    vector<pair<int, int>> events;
    for (auto &in : intervals) {
        events.push_back({in.first, 1});
        events.push_back({in.second, -1});
    }

    sort(events.begin(), events.end(), [](auto &a, auto &b) {
       if (a.first == b.first) return a.second < b.second;
        return a.first < b.first;
    });

    int chairs = 0, maxChairs = 0;
    for (auto &e : events) {
        chairs += e.second;
        maxChairs = max(maxChairs, chairs);
    }

    cout << maxChairs << endl;
    return 0;
}
