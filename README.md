# 🌍 Carbon Footprint Tracker (Arduino UNO + MQ-135)

Read an MQ-135 gas sensor with an Arduino UNO, log the readings with Python, and view them in a browser dashboard. The project also includes an activity-based CO₂ calculator, a spreadsheet analyser and a Gemini chatbot.

> **Note:** this is a learning project. The MQ-135 reacts to several gases and the PPM values here are not calibrated, so do not treat them as CO₂ measurements.

## Features

| Page | What it does |
| --- | --- |
| `index.html` | Landing page linking to the tools below |
| `dashboard_1.html` | Chart and table of the latest 15 sensor readings, refreshed every second |
| `pt.html` | Estimates CO₂ from transport, electricity, food and purchases you enter |
| `dashboard.html` | Charts an Excel file with `Date`, `Source` and `Emissions` columns |
| `ai.html` | Chatbot using the Google Gemini API |

## How it works

```
MQ-135 → Arduino UNO → USB serial → server.py → sensor_data_2.json → dashboard_1.html
```

## Hardware

- Arduino UNO and USB cable
- MQ-135 gas sensor module
- Jumper wires

| MQ-135 pin | Arduino UNO pin |
| --- | --- |
| VCC | 5V |
| GND | GND |
| AO | A0 (change if your sketch reads another analog pin) |

## Getting started

### 1. Clone

```bash
git clone https://github.com/PrathamAsnani/Carbon-Footprint-Tracker-using-Arduino-UNO-MQ-135-Gas-Sensor.git
cd Carbon-Footprint-Tracker-using-Arduino-UNO-MQ-135-Gas-Sensor/public
```

### 2. Start the web pages

The dashboard loads a JSON file, so serve the folder over HTTP. Opening the HTML file directly will not work.

```bash
python -m http.server 8000
```

Open <http://localhost:8000>. Without an Arduino, the real-time dashboard shows the sample data in the repository.

### 3. Log live readings (optional)

The Arduino sketch is **not yet included in this repository**. `server.py` expects lines at 9600 baud in this format:

```
MQ135 Raw Value: 307 | Voltage: 1.50V | Approx. PPM: 1000.23
```

Upload a sketch that prints this, close the Arduino Serial Monitor, set `arduino_port` in `server.py` to your port (for example `COM3` or `/dev/ttyUSB0`), then run this from the `public` folder in a second terminal:

```bash
pip install pyserial
python server.py
```

`server.py` is a data logger, not a web server. It appends to `sensor_data_2.txt` and `sensor_data_2.json`. It currently halves the PPM value the Arduino sends before saving it to JSON.

### 4. Try the spreadsheet analyser

Open the "Analyze Your Carbon Footprint" page and upload `sample_carbon_data.xlsx`.

### 5. Set up the chatbot (optional)

Get a key from [Google AI Studio](https://aistudio.google.com/apikey). In the `public` folder, copy the example file and put your key in the copy:

```bash
cp config.example.js config.js
```

Git ignores `config.js`.

⚠️ A key in browser code is visible to anyone who can load the page. Use it only on your own computer, and **never commit it**. Ignoring the file does not hide it from your web server.

## Limitations

- The MQ-135 is affected by temperature and humidity and needs calibration.
- The calculator's emission factors are rough values with no cited source.
- Not suitable for certified pollution measurement.

## Roadmap

- [ ] Add the Arduino sketch
- [ ] Calibrate the sensor
- [ ] Cite sources for emission factors
- [ ] Move the Gemini call to a backend
- [ ] Add a license

## Contributing

1. Open an issue describing the change.
2. Fork the repository and create a branch.
3. Make one focused change and test it in a browser.
4. Open a pull request that links the issue.

## Authors

- [Pratham Asnani](https://github.com/PrathamAsnani)
- [Charmbytes](https://github.com/Charmbytes)
