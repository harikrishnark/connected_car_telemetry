#include <iostream>
#include <vector>

using namespace std;

// This function calculates the average speed of a car.
double calculate_average_speed(vector<int> speeds) {
  if (speeds.empty()) {
    return 0.0;
  }

  int total_speed = 0;
  for (int i = 0; i < speeds.size(); i++) {
    total_speed += speeds[i];
  }

  double average = static_cast<double>(total_speed) / speeds.size();
  return average;
}

int main() {
  cout << "--- Starting Vehicle Telemetry Analysis (C++ Version) ---\n\n";

  // 1. Create an array (list) of recorded speeds from our car
  vector<int> recorded_speeds = {45, 60, 110, 300, 400, 500, 600, 700};

  cout << "Recorded Speeds (km/h): ";
  for (int speed : recorded_speeds) {
    cout << speed << " ";
  }
  cout << "\n\n";

  // 2. Calculate the average speed
  double average_speed = calculate_average_speed(recorded_speeds);

  // 3. Print the result
  cout << "--- Analysis Summary ---\n";
  cout << "Total Records Analyzed: " << recorded_speeds.size() << "\n";
  cout << "Average Speed: " << average_speed << " km/h\n";

  return 0;
}