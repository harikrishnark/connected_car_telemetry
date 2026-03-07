# Connected Car Telemetry Simulator 🚗🔌

A simplified, "miniature" backend environment demonstrating core concepts required in the Automotive IT sector: **Data Analysis, Embedded Software, and System Reliability.**

This project simulates a connected car continuously streaming telemetry data (speed, engine temperature, RPM) to a cloud server, where it is analyzed for driver safety and mechanical health. It also includes an embedded systems performance test and an automated crash-recovery service.

## 🛠️ Technologies Used
- **Python:** Cloud data parsing and logic evaluation.
- **C++:** Embedded performance demonstration (high-speed calculations).
- **Bash / Linux:** System reliability and automated service recovery (simulating an automotive RTOS/Linux environment).
- **JSON:** Standardized vehicle data formatting.

## 📂 Project Structure

### 1. The Cloud Brain (Python)
- `vehicle_telemetry_analyzer.py`: A script that parses incoming vehicle data and acts as a "Virtual Mechanic." It evaluates rules such as:
  - *Speeding Violations* (e.g., Speed > 120 km/h).
  - *Engine Overheating* (e.g., Temp > 100°C).
  - *Transmission Faults* (e.g., Engine RPM > 3000 while Speed < 60 km/h).
- `telemetry_data.json`: A dummy data file simulating constant streaming data from the vehicle's Engine Control Unit (ECU).

### 2. The Internal Car Computer (C++)
- `vehicle_telemetry_analyzer.cpp`: Internal vehicle hardware relies on high-performance C++. This script demonstrates the ability to write basic, performant C++ code by rapidly calculating the average speed from an array of hardware speed sensors.

### 3. The Safety Net / OS (Bash)
- `startup.sh`: Modern vehicle infotainment and dashboards run on embedded Linux. This Bash script acts as a self-healing background service. It runs the Python analyzer and constantly monitors it. If the analysis software crashes, the bash script logs the error and immediately restarts the service to prevent system downtime.

## 🚀 How to Run

**1. Run the Python Analyzer:**
```bash
python3 vehicle_telemetry_analyzer.py
```

**2. Compile and Run the C++ Performance Script:**
```bash
g++ vehicle_telemetry_analyzer.cpp -o analyzer_cpp
./analyzer_cpp
```

**3. Test the Bash Crash-Recovery Service:**
```bash
chmod +x startup.sh
./startup.sh
```

## 🎯 Purpose
This project was built to transition IT Automation skills into the Connected Mobility space, demonstrating a solid understanding of cloud-to-vehicle pipelines, embedded language fundamentals, and Linux system reliability.
