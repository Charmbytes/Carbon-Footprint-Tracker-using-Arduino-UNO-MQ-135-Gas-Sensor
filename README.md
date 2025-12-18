🌍 Carbon Footprint Tracker using Arduino UNO & MQ-135 Gas Sensor

📌 Project Overview
The Carbon Footprint Tracker is an end-to-end IoT and Web-based system designed to measure, analyze, and visualize air quality and carbon emissions in real time. The project integrates Arduino hardware, gas sensors, Python-based data logging, and a modern web dashboard with AI chatbot support to promote environmental awareness and sustainability.
This system collects real-time air quality data using an MQ-135 gas sensor connected to an Arduino UNO, processes the data on a computer using Python, and visualizes the results through interactive dashboards and charts. Additionally, an AI chatbot is integrated to provide insights and sustainability guidance.

🎯 Objectives
Measure air quality and carbon-related gas concentration in real time
Log sensor data automatically for future analysis
Visualize emissions using interactive dashboards
Enable users to upload and analyze historical emission data
Provide AI-powered sustainability insights
Promote awareness about carbon footprint and environmental impact

🔌 Hardware Components

1️⃣ Arduino UNO

Arduino UNO is a microcontroller board based on the ATmega328P. It acts as the central controller that reads analog data from the gas sensor and sends it to the computer via serial communication.
Key Features:
14 Digital I/O Pins
6 Analog Input Pins
USB Interface for power and data
Easy programming via Arduino IDE

2️⃣ MQ-135 Gas Sensor
The MQ-135 is an air quality sensor capable of detecting gases such as:
Carbon Dioxide (CO₂)
Ammonia (NH₃)
Benzene
Alcohol
Smoke
It provides an analog output proportional to gas concentration, making it suitable for environmental monitoring projects.
Why MQ-135?
Low cost
High sensitivity
Widely used in air quality monitoring

💻 Software Components

🔹 Arduino Firmware
The Arduino continuously reads analog values from the MQ-135 sensor and sends formatted readings over the serial port.

Responsibilities:
Read sensor raw values
Estimate gas concentration (PPM)
Send data to PC via USB serial

🔹 Python Data Logger

A Python script is used to interface with Arduino using the pySerial library.

Key Functions:
Reads serial data from Arduino UNO
Extracts raw values and PPM using Regex

Stores data in:

.txt file (raw logs)

.json file (structured data)

Maintains historical sensor records
This enables seamless integration with dashboards and analytics tools.

🔹 Web Frontend (HTML, CSS, JavaScript)
The frontend is designed as a single-page modern web application featuring:
Animated landing page
Real-time dashboards
KPI cards (average, total, highest emissions)
Charts using Chart.js
Excel file upload for historical analysis
Responsive UI with particle animations

🔹 AI Chatbot Module
An AI-powered chatbot is integrated using Google Gemini API to:
Answer user queries related to sustainability
Explain carbon footprint concepts
Provide eco-friendly recommendations
This makes the system interactive and educational.

⚠️ Limitations
MQ-135 requires calibration for accurate PPM
Sensor affected by temperature & humidity
Not suitable for certified pollution measurement
