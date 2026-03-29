import requests
import csv
import time
from datetime import datetime

LAT_MIN = 3.5
LAT_MAX = 6.0
LON_MIN = 100.0
LON_MAX = 102.5

file_name = "data.csv"

try:
    with open(file_name, 'x', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["timestamp", "icao24", "callsign", "latitude", "longitude", "altitude"])
except FileExistsError:
    pass


def fetch_data():
    url = "https://opensky-network.org/api/states/all?lamin=3.5&lomin=100&lamax=6.0&lomax=102.5"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code != 200:
            print("API Error:", response.status_code)
            return []

        data = response.json()
        return data.get("states", [])

    except Exception as e:
        print("Request failed:", e)
        return []


def filter_perak(states):
    filtered = []

    for s in states:
        lat = s[6]
        lon = s[5]

        if lat and lon:
            if LAT_MIN <= lat <= LAT_MAX and LON_MIN <= lon <= LON_MAX:
                filtered.append({
                    "icao24": s[0],
                    "callsign": s[1],
                    "latitude": lat,
                    "longitude": lon,
                    "altitude": s[7]
                })

    return filtered


def save_data(records):
    with open(file_name, 'a', newline='') as file:
        writer = csv.writer(file)
        for r in records:
            writer.writerow([
                datetime.now(),
                r["icao24"],
                r["callsign"],
                r["latitude"],
                r["longitude"],
                r["altitude"]
            ])


while True:
    print("Fetching data...")
    states = fetch_data()

    if states:
        perak_planes = filter_perak(states)
        save_data(perak_planes)
        print(f"Saved {len(perak_planes)} records")
    else:
        print("No data received")

    print("Waiting 20 minutes...\n")
    time.sleep(1200)