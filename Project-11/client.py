
from pysimplesoap.client import SoapClient


# Connect to the SOAP Web Service
client = SoapClient(
    location='http://127.0.0.1:8000/',
    action='http://127.0.0.1:8000/',
    namespace='http://example.com/triangle',
    soap_ns='soap'
)


# Coordinates of three points (WGS84)
# Point A: Tehran
lat1 = 35.6892
lon1 = 51.3890

# Point B: Karaj
lat2 = 35.8400
lon2 = 50.9391

# Point C: Qazvin
lat3 = 36.2688
lon3 = 50.0041


# Call the SOAP Web Service
try:
    response = client.CalculatePerimeter(
        lat1=lat1,
        lon1=lon1,
        lat2=lat2,
        lon2=lon2,
        lat3=lat3,
        lon3=lon3
    )

    perimeter = float(str(response.perimeter_m))

    print("\nSOAP Web Service Result")
    print("----------------------")
    print("Triangle Perimeter:", perimeter, "meters")
    print("Triangle Perimeter:", round(perimeter / 1000, 3), "kilometers")

except Exception as error:
    print("Error:", error)

