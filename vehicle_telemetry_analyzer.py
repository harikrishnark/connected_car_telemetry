import json
import time

def load_telemetry_data(filepath):
    """Loads simulated vehicle telemetry data from a JSON file."""
    try:
        with open(filepath, 'r') as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        return []

def analyze_telemetry(data):
    """Analyzes the telemetry data for speed violations and engine health."""
    if not data:
        print("No data to analyze.")
        return

    total_speed = 0
    max_engine_temp = 0
    speed_violations = 0
    SPEED_LIMIT = 120 # km/h - Example highway speed limit for our simulation

    print("--- Starting Vehicle Telemetry Analysis ---")
    
    for entry in data:
        timestamp = entry.get('timestamp')
        speed = entry.get('speed_kmh', 0)
        temp = entry.get('engine_temp_c', 0)
        rpm = entry.get('rpm', 0)

        total_speed += speed
        
        # Check max engine temperature
        if temp > max_engine_temp:
            max_engine_temp = temp
        if rpm > 3000:
            print(f"⚠️ HIGH RPM ALERT at {timestamp[-9:-1]}: {rpm} RPM")    
        # Check for High RPM at low speed
        if rpm > 3000 and speed < 60:
            print(f"⚠️ HIGH RPM ALERT at {timestamp[-9:-1]}: {rpm} RPM at {speed} km/h. Potential transmission issue.")

        # Check for speeding
        if speed > SPEED_LIMIT:
            speed_violations += 1
            print(f"⚠️ SPEEDING ALERT at {timestamp[-9:-1]}: {speed} km/h (Limit: {SPEED_LIMIT})")
        else:
            print(f"Log {timestamp[-9:-1]}: {speed} km/h, Temp: {temp}°C, {rpm} RPM - OK")

        # Simulate real-time processing delay (e.g., data streaming in)
        time.sleep(0.5)

    avg_speed = total_speed / len(data)
    
    print("\n--- Analysis Summary ---")
    print(f"Total Records Analyzed: {len(data)}")
    print(f"Average Speed: {avg_speed:.2f} km/h")
    print(f"Max Engine Temperature: {max_engine_temp} °C")
    if max_engine_temp > 100:
        print("⚠️ WARNING: Engine temperature exceeded 100°C. Maintenance recommended.")
    print(f"Speeding Violations: {speed_violations}")

if __name__ == "__main__":
    print("Initializing Connected Car Telemetry System...\n")
    data_file = "telemetry_data.json"
    telemetry_records = load_telemetry_data(data_file)
    analyze_telemetry(telemetry_records)
