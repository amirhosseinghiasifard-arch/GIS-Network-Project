
# Nearest Pharmacy Finder
# GIS Project - Python and Tkinter

import tkinter as tk
from tkinter import messagebox
import math
import xml.etree.ElementTree as ET


# Calculate distance between two geographical points
def calculate_distance(lat1, lon1, lat2, lon2):

    radius = 6371

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (math.sin(dlat / 2) ** 2 +
         math.cos(lat1) * math.cos(lat2) *
         math.sin(dlon / 2) ** 2)

    # Prevent small calculation errors
    a = max(0, min(1, a))

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return radius * c


# Read pharmacy information from KML file
def read_pharmacies(filename):

    pharmacies = []

    tree = ET.parse(filename)
    root = tree.getroot()

    for placemark in root.iter():

        if placemark.tag.endswith("Placemark"):

            name = "داروخانه بدون نام ثبت‌شده"
            coordinates = None

            # Read the pharmacy name
            for element in placemark:

                if element.tag.endswith("name") and element.text:
                    name = element.text.strip()
                    break

            # Read coordinates
            for element in placemark.iter():

                if element.tag.endswith("coordinates"):
                    coordinates = element.text
                    break

            if coordinates and coordinates.strip():

                try:
                    point = coordinates.strip().split()[0]
                    lon, lat, *_ = point.split(",")

                    lat = float(lat)
                    lon = float(lon)

                    if -90 <= lat <= 90 and -180 <= lon <= 180:

                        pharmacies.append({
                            "name": name,
                            "lat": lat,
                            "lon": lon
                        })

                except (ValueError, IndexError):
                    continue

    return pharmacies


# Find the nearest pharmacy
def find_nearest_pharmacy(user_lat, user_lon, pharmacies):

    nearest = None
    min_distance = float("inf")

    for pharmacy in pharmacies:

        distance = calculate_distance(
            user_lat,
            user_lon,
            pharmacy["lat"],
            pharmacy["lon"]
        )

        if distance < min_distance:
            min_distance = distance
            nearest = pharmacy

    return nearest, min_distance


# Main program
def main():

    window = tk.Tk()
    window.title("Nearest Pharmacy Finder")
    window.geometry("420x330")

    try:
        pharmacies = read_pharmacies("tehran_pharmacies.kml")

    except (OSError, ET.ParseError) as error:
        messagebox.showerror(
            "Error",
            f"خطا در خواندن فایل KML: {error}",
            parent=window
        )
        window.destroy()
        return

    if not pharmacies:
        messagebox.showerror(
            "Error",
            "هیچ داروخانه معتبری در فایل پیدا نشد.",
            parent=window
        )
        window.destroy()
        return

    tk.Label(
        window,
        text="یافتن نزدیک‌ترین داروخانه تهران",
        font=("Tahoma", 14, "bold")
    ).pack(pady=15)

    tk.Label(
        window,
        text="عرض جغرافیایی (Latitude):"
    ).pack()

    latitude_entry = tk.Entry(window)
    latitude_entry.pack(pady=5)

    tk.Label(
        window,
        text="طول جغرافیایی (Longitude):"
    ).pack()

    longitude_entry = tk.Entry(window)
    longitude_entry.pack(pady=5)

    result_label = tk.Label(
        window,
        text="",
        font=("Tahoma", 10)
    )
    result_label.pack(pady=15)

    # Search for the nearest pharmacy
    def search_pharmacy():

        try:
            latitude = float(latitude_entry.get())
            longitude = float(longitude_entry.get())

            if not -90 <= latitude <= 90:
                raise ValueError(
                    "عرض جغرافیایی باید بین 90- و 90 باشد."
                )

            if not -180 <= longitude <= 180:
                raise ValueError(
                    "طول جغرافیایی باید بین 180- و 180 باشد."
                )

            nearest, distance = find_nearest_pharmacy(
                latitude,
                longitude,
                pharmacies
            )

            if nearest is None:
                messagebox.showerror(
                    "Error",
                    "داروخانه‌ای برای نمایش پیدا نشد.",
                    parent=window
                )
                return

            result_label.config(
                text=f"نزدیک‌ترین داروخانه: {nearest['name']}\n"
                     f"فاصله: {distance:.2f} کیلومتر\n"
                     f"مختصات: {nearest['lat']}, {nearest['lon']}"
            )

        except ValueError as error:
            messagebox.showerror(
                "خطا",
                str(error),
                parent=window
            )

if __name__ == "__main__":
    main()
