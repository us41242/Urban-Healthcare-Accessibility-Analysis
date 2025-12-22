import osmnx as ox
import geopandas as gpd
import networkx as nx
from shapely.geometry import Point, Polygon
import matplotlib.pyplot as plt

# Load the data
print("⏳ Loading data...")
G = ox.load_graphml("data/las_vegas_network.graphml")
hospitals = gpd.read_file("data/las_vegas_hospitals.geojson")

# --- STEP 1: ADD PHYSICS ---
print("🚗 Calculating travel speeds...")
G = ox.add_edge_speeds(G)
G = ox.add_edge_travel_times(G)

# --- STEP 2: PROJECT EVERYTHING TO METERS ---
# This is the critical fix. We project the graph to UTM (meters)
G_proj = ox.project_graph(G)

# NOW, we must project the hospitals to match the graph's system
# The graph knows which UTM zone Las Vegas is in; we copy that logic.
hospitals_proj = hospitals.to_crs(G_proj.graph['crs'])

# --- STEP 3: PICK A VALID TARGET ---
# Let's filter out "Unknown" names so the title looks better
named_hospitals = hospitals_proj[hospitals_proj['name'] != 'Unknown']

# Pick the first one that has a real name
target_hospital = named_hospitals.iloc[0]
print(f"🏥 Analyzing access for: {target_hospital['name']}")

# --- STEP 4: ANALYSIS ---
# Get coordinates from the *projected* (meters) hospital data
X = target_hospital.geometry.x
Y = target_hospital.geometry.y

# Find the nearest street node to this point
center_node = ox.distance.nearest_nodes(G_proj, X, Y)

# Calculate 15-minute isochrone (900 seconds)
trip_time = 15 
travel_speed_seconds = trip_time * 60
subgraph = nx.ego_graph(G_proj, center_node, radius=travel_speed_seconds, distance='travel_time')

# --- STEP 5: VISUALIZE ---
node_points = [Point((data['x'], data['y'])) for node, data in subgraph.nodes(data=True)]
bounding_poly = gpd.GeoSeries(node_points).unary_union.convex_hull

print("✨ Analysis complete! Generating map...")

fig, ax = plt.subplots(figsize=(10, 10))

# 1. Plot the 15-min drive zone (Green)
gpd.GeoSeries([bounding_poly]).plot(ax=ax, color='#00CC66', alpha=0.6, zorder=3, label='15-min Drive')

# 2. Plot the Hospital (Red)
gpd.GeoSeries([target_hospital.geometry]).plot(ax=ax, color='red', marker='P', markersize=300, zorder=5, label='Hospital')

# 3. Add a basemap context (Optional, draws simple streets)
# We use the bounding box of our polygon to set the zoom
minx, miny, maxx, maxy = bounding_poly.bounds
ax.set_xlim(minx - 1000, maxx + 1000)
ax.set_ylim(miny - 1000, maxy + 1000)

plt.title(f"15-Minute Drive Time: {target_hospital['name']}")
plt.legend()
plt.axis('off') # Hide the axis numbers
plt.show()