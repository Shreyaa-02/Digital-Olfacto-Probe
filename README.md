# Digital Olfacto-Probe

**A low-cost electronic nose that explores whether fasting breath can help estimate blood glucose without a finger prick.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Arduino](https://img.shields.io/badge/Arduino-Nano%2033%20BLE%20Sense-00979D)
![Sensors](https://img.shields.io/badge/Gas%20sensors-5-orange)
![Status](https://img.shields.io/badge/Status-Student%20prototype-lightgrey)

<p align="center">
  <img src="images/prototype.jpg" width="620" alt="Prototype with the sensor array and Arduino in a glass chamber, next to a breath sampling bag">
</p>

My B.Tech Biomedical Engineering capstone at Thapar Institute of Engineering and Technology, November 2023 to November 2024. It was a group project.

## At a glance

| | |
|---|---|
| **Problem** | Checking blood glucose usually means drawing blood, which is uncomfortable to repeat |
| **Idea** | Acetone in breath is linked to how the body handles glucose, and cheap gas sensors can respond to it |
| **Built** | A sealed chamber with five gas sensors, an Arduino and a Python data pipeline |
| **Tested on** | 35 lab acetone readings, then fasting breath from 7 participants |
| **Main finding** | MQ7, MQ2 and MQ135 tracked acetone best (r = 0.952, 0.906 and 0.904) |

## My role

- Reviewed 20+ papers on electronic noses and breath analysis
- Worked on the proposed methodology
- Collected breath samples from 7 participants
- Analysed the hardware results
- Worked on the machine learning models (LSTM, Random Forest and RNN)

Circuit design, sterilization and cost analysis were done by my teammates, and parts of the modelling were shared.

## How it works

```mermaid
flowchart LR
    A[Breath sample<br/>in Tedlar bag] --> B[Sealed glass<br/>chamber]
    B --> C[Five gas<br/>sensors]
    C --> D[Arduino Nano<br/>33 BLE Sense]
    D --> E[Python logs<br/>to Excel]
    E --> F[Filtering:<br/>DWT and<br/>Savitzky-Golay]
    F --> G[Models: LSTM,<br/>Random Forest,<br/>RNN]
```

1. **Test the sensors.** We evaporated measured amounts of acetone in the chamber and took five readings at each of seven levels, from 6.25 to 2500 ppm.
2. **Collect breath.** Each participant gave three breath readings after a 12-hour fast, along with a glucometer reading for comparison.
3. **Clean the signal.** We compared three filters and chose DWT and Savitzky-Golay over Butterworth.
4. **Model glucose.** We compared LSTM, Random Forest and RNN models and chose the LSTM.

## Results

![Line chart of MQ2, MQ135 and MQ7 readings rising with acetone concentration](images/sensor_response.svg)

| Sensor | Correlation with acetone (r) | Sensitivity (reading per ppm) |
|---|---|---|
| **MQ7** | **0.952** | 0.0343 |
| **MQ2** | **0.906** | 0.0666 |
| **MQ135** | **0.904** | 0.0707 |
| MQ3 | 0.647 | 0.0218 |
| MICS | 0.173 | 0.0160 |

MQ7 followed acetone most closely, while MQ135 and MQ2 changed the most per ppm. The MICS result is unreliable because of a [data issue](data/README.md).

## Limitations

- **Small sample.** Seven participants, all with normal fasting glucose, can't show that the device estimates glucose. That is why I don't quote glucose model scores here.
- **High test levels.** Most lab acetone levels were far above the 0.5 to 2 ppm usually seen in healthy breath, and the response below about 30 ppm was not consistent.
- **Not a medical device.** This is a student prototype.

The next steps would be more participants, including people with diabetes, sensor tests at breath-level acetone, and model testing on people the model has never seen.

## Run it

You need Python 3.10 or newer. The first script has no other dependencies.

```bash
# Reproduce the sensor results table
python src/sensor_response.py

# Early regression models on the acetone data
pip install -r requirements.txt
python src/acetone_regression.py
```

## Repository

```text
├── firmware/olfacto_probe/    Arduino sketch that reads the five sensors
├── src/
│   ├── sensor_response.py     Correlation and sensitivity of each sensor
│   ├── acetone_regression.py  Linear, Random Forest and SVR models on acetone data
│   ├── collect_data.py        Logs sensor readings to Excel over serial
│   └── preprocess.py          Compares the three filters
├── data/                      Lab acetone readings and notes
└── images/
```

The code is tidied up from the original project files. The glucose model code is not included, and the participants' recordings are kept private.
