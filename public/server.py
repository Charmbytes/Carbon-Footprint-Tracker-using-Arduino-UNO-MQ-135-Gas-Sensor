
import serial
import time
import json
import os
import re

# Configure Arduino connection
arduino_port = "COM3"   # Change this if your Arduino uses a different port
baud_rate = 9600
file_name_txt = "sensor_data_2.txt"
file_name_json = "sensor_data_2.json"

def main():
    try:
        # Connect to Arduino
        ser = serial.Serial(arduino_port, baud_rate, timeout=1)
        time.sleep(2)
        print(f"Connected to Arduino on {arduino_port}")

        # Load previous JSON data if exists
        if os.path.exists(file_name_json):
            with open(file_name_json, "r") as fjson:
                try:
                    sensor_list = json.load(fjson)
                except:
                    sensor_list = []
        else:
            sensor_list = []

        # Regex to extract numeric values
        pattern = re.compile(r"MQ135 Raw Value:\s*(\d+).*Approx\. PPM:\s*([\d.]+)")

        while True:
            if ser.in_waiting > 0:
                line = ser.readline().decode("utf-8").strip()
                if not line:
                    continue

                print("Received:", line)

                # Save to text file
                with open(file_name_txt, "a") as f:
                    f.write(line + "\n")

                # Try to extract raw and ppm values
                match = pattern.search(line)
                if match:
                    raw_value = int(match.group(1))
                    approx_ppm = (float(match.group(2)))
                    approx_ppm = approx_ppm/2

                    # Create data entry
                    sensor_entry = {
                        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                        "mq135_raw": raw_value,
                        "approx_ppm": approx_ppm
                    }

                    # Add to list and save to JSON
                    sensor_list.append(sensor_entry)
                    with open(file_name_json, "w") as fjson:
                        json.dump(sensor_list, fjson, indent=4)

    except KeyboardInterrupt:
        print("\nStopped by user.")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
    '''
import serial
import time

ser = serial.Serial("COM3", 9600, timeout=1)
time.sleep(2)
print("Connected. Listening...")

while True:
    if ser.in_waiting > 0:
        line = ser.readline().decode('utf-8', errors='ignore').strip()
        if line:
            print("→", line)
            '''

