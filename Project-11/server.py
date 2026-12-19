
from http.server import HTTPServer
from pysimplesoap.server import SoapDispatcher, SOAPHandler
from geographiclib.geodesic import Geodesic


def calculate_distance(lat1, lon1, lat2, lon2):
    result = Geodesic.WGS84.Inverse(lat1, lon1, lat2, lon2)
    return result['s12']


def calculate_perimeter(lat1, lon1, lat2, lon2, lat3, lon3):
    points = [(lat1, lon1), (lat2, lon2), (lat3, lon3)]

    for lat, lon in points:
        if not -90 <= lat <= 90:
            raise ValueError("Invalid latitude")

        if not -180 <= lon <= 180:
            raise ValueError("Invalid longitude")

    side_ab = calculate_distance(lat1, lon1, lat2, lon2)
    side_bc = calculate_distance(lat2, lon2, lat3, lon3)
    side_ca = calculate_distance(lat3, lon3, lat1, lon1)

    perimeter = side_ab + side_bc + side_ca

    return {'perimeter_m': perimeter}


dispatcher = SoapDispatcher(
    name='TriangleService',
    location='http://127.0.0.1:8000/',
    action='http://127.0.0.1:8000/',
    namespace='http://example.com/triangle',
    prefix='ns0',
    trace=True
)

dispatcher.register_function(
    'CalculatePerimeter',
    calculate_perimeter,
    returns={'perimeter_m': float},
    args={
        'lat1': float,
        'lon1': float,
        'lat2': float,
        'lon2': float,
        'lat3': float,
        'lon3': float
    }
)


if __name__ == '__main__':
    server = HTTPServer(('127.0.0.1', 8000), SOAPHandler)
    server.dispatcher = dispatcher

    print("Triangle SOAP Web Service is running...")
    print("Address: http://127.0.0.1:8000/")

    server.serve_forever()
