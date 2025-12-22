import osmnx as ox
import geopandas as gpd
import networkx as nx
from shapely.geometry import Point, Polygon
import matplotlib.pyplot as plt

# Load the data we saved earlier
print("⏳ Loading data (this may take a moment)...")
G = ox.load_graphml("data/las_vegas_network.graphml")
hospitals = gpd.read_file("data/las_vegas_hospitals.geojson")

# --- STEP 1: PREPARE THE NETWORK FOR ANALYSIS ---
print("🚗 Calculating travel speeds across the network...")
# Add estimated speeds to each edge based on road type
G = ox.add_edge_speeds(G)
# Then calculate travel time (in seconds) for each edge
G = ox.add_edge_travel_times(G)

# --- STEP 2: SELECT A HOSPITAL TO ANALYZE ---
target_hospital = hospitals.iloc[0] 
print(f"🏥 Analyzing access for: {target_hospital['name']}")

# --- STEP 3: FIND THE NEAREST NODE IN THE NETWORK ---
# Project the graph to UTM (for accurate distance calculations)
G_proj = ox.project_graph(G)
X = target_hospital.geometry.x
Y = target_hospital.geometry.y

# Find the nearest node to the hospital location
center_node = ox.distance.nearest_nodes(G_proj, X, Y)

# --- STEP 4: COMPUTE THE ISOCHRONE (15-MINUTE DRIVE TIME) ---
trip_time = 15 # minutes
travel_speed_seconds = trip_time * 60

# Generate the subgraph of all nodes reachable within the travel time
subgraph = nx.ego_graph(G_proj, center_node, radius=travel_speed_seconds, distance='travel_time')

# --- STEP 5: CREATE A POLYGON OF THE REACHABLE AREA ---
# Convert the reachable nodes into a polygon shape
node_points = [Point((data['x'], data['y'])) for node, data in subgraph.nodes(data=True)]
bounding_poly = gpd.GeoSeries(node_points).unary_union.convex_hull

print("✨ Analysis complete! Generating map...")

# --- STEP 6: VISUALIZE THE RESULTS ---
fig, ax = plt.subplots(figsize=(10, 10))
# 1. Plot the hospital location (Red 'P' marker)
gpd.GeoSeries([target_hospital.geometry]).plot(ax=ax, color='red', marker='P', markersize=200, zorder=5, label='Hospital')
# 2. Plot the isochrone polygon (Green shaded area)
gpd.GeoSeries([bounding_poly]).plot(ax=ax, color='green', alpha=0.4, label='15-min Drive Time')
# 3. Plot the street network (Light gray lines)
plt.title(f"15-Minute Drive Time: {target_hospital['name']}")
plt.legend()
plt.show()