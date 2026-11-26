#include <iostream>
#include <iomanip>
#include <cmath>

using namespace std;

void formattedSin() {
    constexpr double PI = 3.14159265358979323846;


    //Table head
    cout << left << setw(8) << "x,grad" << " | "
        << setw(16) << "sin(x)";
    cout << setfill('-') << setw(24) << "\n" << setfill(' ') << "\n";
    //Table body
    for (int x = 0; x <= 180; x += 15) {
        double radians = x * PI / 180;
        double y = sin(radians);
        cout << right << setw(8) << x << " | "
            << left << setw(16) << fixed << setprecision(4) << y << "\n";
    }
}


int main() {
    formattedSin();

    return 0;
}