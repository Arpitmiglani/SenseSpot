import osmnx as ox
import pandas as pd

place_name = "Jalandhar, Punjab, India"

tags = {
    "amenity": ["cafe", "restaurant", "fast_food"]
}

# ✅ UPDATED FUNCTION NAME
gdf = ox.features_from_place(place_name, tags)

df = gdf[["name", "amenity", "addr:street", "geometry"]].dropna(subset=["name"])

df["latitude"] = df.geometry.centroid.y
df["longitude"] = df.geometry.centroid.x

df = df.rename(columns={
    "amenity": "category",
    "addr:street": "address"
})

df["rating"] = 4.0  # default rating

def generate_tags(category):
    category = category.lower()  # normalize case

    if category == "cafe":
        return "work coffee quiet"
    elif category == "fastfood" or category == "fast food":
        return "quick bite budget"
    elif category == "park":
        return "family date relax"
    else:
        return "family date dinner"


df["tags"] = df["category"].apply(generate_tags)

df_final = df[[
    "name", "category", "tags", "rating",
    "latitude", "longitude", "address"
]]

df_final.to_csv("data/places.csv", index=False)

print("✅ Jalandhar places fetched and saved successfully")

