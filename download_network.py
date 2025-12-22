import osmnx as ox
import time

def download_street_network(place_name):
    print(f"Downloading street network for: {place_name}...")
    start_time = time.time()
    
    # Download the street network graph for the specified place
    G = ox.graph_from_place(place_name, network_type='drive')
    
    elapsed = time.time() - start_time
    print(f"✅ Download complete in {elapsed:.2f} seconds.")
    
    # Print stats about the graph
    print(f"Nodes: {len(G.nodes)}")
    print(f"Edges: {len(G.edges)}")
    
    return G

if __name__ == "__main__":
    
    PLACE = "Las Vegas, Nevada, USA"
    
    G = download_street_network(PLACE)

    # Optionally, plot the graph    
    print("Generating plot...")
    ox.plot_graph(G)