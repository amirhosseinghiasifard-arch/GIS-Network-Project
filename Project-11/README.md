
# Project 11 - Triangle Perimeter Web Service

## Course
Computer Networks

## Project Description
This project implements a SOAP Web Service using Python and PySimpleSOAP.

The service receives the geographic coordinates of three points in the WGS84 coordinate system and calculates the perimeter of the triangle formed by these points.

GeographicLib is used to calculate the geodesic distance between the points.

## Technologies Used
- Python
- PySimpleSOAP
- GeographicLib
- SOAP Web Service

## Files
- server.py: SOAP Web Service server.
- client.py: Client program that sends coordinates and receives the result.
- requirements.txt: Required Python packages.
- screenshots: Images of the execution results.

## How to Run

### 1. Install the required packages

```bash
pip install -r requirements.txt
```

### 2. Start the server

```bash
python server.py
```

### 3. Run the client

Open another terminal and run:

```bash
python client.py
```

## Sample Result

Triangle Perimeter: 281226.2790941143 meters

Triangle Perimeter: 281.226 kilometers

## Coordinate System
WGS84
