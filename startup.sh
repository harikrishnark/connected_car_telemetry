#!/bin/bash

# Automotive IT Simulation: Crash-Recovery Script
# Modern cars run on embedded Linux. If a critical software component crashes,
# it needs to automatically restart without the driver noticing.

echo "[SYSTEM] Starting Car Cloud Telemetry Service..."
LOG_FILE="telemetry_service.log"

while true; do
    echo "[SYSTEM] Launching vehicle_telemetry_analyzer.py at $(date)" | tee -a $LOG_FILE
    
    # Run the python script
    python3 vehicle_telemetry_analyzer.py >> $LOG_FILE 2>&1
    
    # Check the exit status
    EXIT_CODE=$?
    
    if [ $EXIT_CODE -eq 0 ]; then
        echo "[SYSTEM] Service completed successfully." | tee -a $LOG_FILE
        break # Exit the loop if it finishes normally
    else
        echo "[ERROR] Service crashed with exit code $EXIT_CODE! Restarting in 3 seconds..." | tee -a $LOG_FILE
        sleep 3
    fi
done
