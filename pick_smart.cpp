#include <bits/stdc++.h>
using namespace std;

struct Line {
    double x1, y1, x2, y2;
};

double dist(double x1, double y1, double x2, double y2) {
    return hypot(x2 - x1, y2 - y1);
}

// Shoelace formula for area of polygon
double polygonArea(vector<pair<double, double>> &pts) {
    double area = 0;
    int n = pts.size();
    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n;
        area += pts[i].first * pts[j].second - pts[j].first * pts[i].second;
    }
    return fabs(area) / 2.0;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;
    vector<Line> sticks(N);
    for (int i = 0; i < N; i++)
        cin >> sticks[i].x1 >> sticks[i].y1 >> sticks[i].x2 >> sticks[i].y2;

    // Build adjacency list (for endpoint graph)
    map<pair<double, double>, vector<pair<double, double>>> adj;
    double totalLen = 0;

    for (auto &s : sticks) {
        adj[{s.x1, s.y1}].push_back({s.x2, s.y2});
        adj[{s.x2, s.y2}].push_back({s.x1, s.y1});
        totalLen += dist(s.x1, s.y1, s.x2, s.y2);
    }

    // Find cycle (closed shape)
    set<pair<double,double>> visited;
    vector<pair<double,double>> polygon;
    bool found = false;

    function<bool(pair<double,double>, pair<double,double>)> dfs = [&](pair<double,double> node, pair<double,double> parent) {
        visited.insert(node);
        polygon.push_back(node);
        for (auto &nxt : adj[node]) {
            if (nxt == parent) continue;
            if (visited.count(nxt)) {
                polygon.push_back(nxt);
                found = true;
                return true;
            }
            if (dfs(nxt, node)) return true;
        }
        polygon.pop_back();
        return false;
    };

    for (auto &kv : adj) {
        if (!visited.count(kv.first)) {
            polygon.clear();
            if (dfs(kv.first, {-1, -1})) break;
        }
    }

    if (!found) {
        cout << "Abandoned\n";
        return 0;
    }

    // Remove duplicate last node if same as first
    if (polygon.front() == polygon.back()) polygon.pop_back();

    // Area of closed shape (Kalyan)
    double areaK = polygonArea(polygon);

    // Perimeter of closed figure
    double perim = 0;
    for (int i = 0; i < (int)polygon.size(); i++) {
        int j = (i + 1) % polygon.size();
        perim += dist(polygon[i].first, polygon[i].second, polygon[j].first, polygon[j].second);
    }

    // Leftover total stick length
    double leftover = totalLen - perim;

    // Computer’s maximum area (as circle)
    double areaC = (leftover * leftover) / (4 * M_PI);

    if (areaK > areaC) cout << "Kalyan\n";
    else cout << "Computer\n";

    return 0;
}
