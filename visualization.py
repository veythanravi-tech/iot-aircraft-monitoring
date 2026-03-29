import pandas as pd
import folium
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])

m = folium.Map(location=[4.5, 101.0], zoom_start=7)

for _, row in df.iterrows():
    if pd.notna(row["latitude"]) and pd.notna(row["longitude"]):
        folium.Marker(
            location=[row["latitude"], row["longitude"]],
            popup=f"{row['callsign']} | Alt: {row['altitude']}"
        ).add_to(m)

m.save("map.html")

plt.figure()
plt.plot(df["timestamp"], df["altitude"])
plt.xlabel("Time")
plt.ylabel("Altitude")
plt.title("Altitude over Time")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()