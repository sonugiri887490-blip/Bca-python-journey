#include <iostream>
#include <vector>
using namespace std;

class SearchEngine {
public:
    int binarySearch(const vector<int>& arr, int target) {
        int left = 0, right = arr.size() - 1;
        while (left <= right) {
            int mid = left + (right - left) / 2;
            if (arr[mid] == target) return mid;
            if (arr[mid] < target) left = mid + 1;
            else right = mid - 1;
        }
        return -1;
    }
};

int main() {
    vector<int> scores = {72, 85, 90, 94, 99};
    SearchEngine engine;
    cout << "Target found at index: " << engine.binarySearch(scores, 94) << endl;
    return 0;
}
