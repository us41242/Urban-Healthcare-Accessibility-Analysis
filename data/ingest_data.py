import osmnx as ox
import geopandas as gpd
import os

# Configuration
PLACE = "Las Vegas, Nevada"
DATA_DIR = "data"

def ingest_data():
    print(f"📍 Fetching data for: {PLACE}")

    # 1. Download Street Network (Drive)
    print("   Downloading street network...")
    G = ox.graph_from_place(PLACE, network_type='drive')
    
    # Save the graph to GraphML format
    save_path_graph = os.path.join(DATA_DIR, "las_vegas_network.graphml")
    ox.save_graphml(G, save_path_graph)
    print(f"   ✅ Network saved to {save_path_graph}")

    # 2. Download Hospitals
    print("   Downloading hospitals and clinics...")
    # Define tags for healthcare facilities
    tags = {'amenity': ['hospital', 'clinic', 'doctors'], 'emergency': 'yes'}
    
    hospitals = ox.features_from_place(PLACE, tags)
    
    # Use centroids for point representation
    hospitals['geometry'] = hospitals.centroid
    
    # Keep only relevant columns to keep file size down
    cols = ['name', 'amenity', 'geometry']
    hospitals = hospitals[cols].fillna('Unknown')

    # Save to GeoJSON
    save_path_hospitals = os.path.join(DATA_DIR, "las_vegas_hospitals.geojson")
    hospitals.to_file(save_path_hospitals, driver='GeoJSON')
    print(f"   ✅ Found {len(hospitals)} facilities.")
    print(f"   ✅ Hospitals saved to {save_path_hospitals}")

if __name__ == "__main__":
    # Create data dir if it doesn't exist
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        
    ingest_data()