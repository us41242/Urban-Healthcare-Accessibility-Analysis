# Urban Healthcare Accessibility Analysis

## Project Overview
This project performs a spatial analysis of healthcare accessibility in urban environments. Moving beyond simple Euclidean (straight-line) distance, this analysis calculates **isochrones** (drive-time polygons) to determine which residential areas are within a 15-minute drive of an emergency room or urgent care facility.

The goal is to identify "healthcare deserts"—areas with high population density but low physical access to critical care.

## Key Features
* **Isochrone Mapping:** Generates 5, 10, and 15-minute drive-time polygons using the underlying street network.
* **Network Analysis:** Utilizes OpenStreetMap (OSM) data for accurate street graph modeling.
* **Spatial Joins:** Intersects drive-time polygons with Census tract data to quantify at-risk populations.
* **Interactive Visualization:** Exports dynamic `.html` maps for data exploration.

## Technologies Used
* **Python 3.10+**
* **GeoPandas:** For geospatial dataframe manipulation.
* **OSMnx:** For retrieving and analyzing street networks.
* **Folium / Kepler.gl:** For interactive map rendering.
* **Shapely:** For geometric operations.

## Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/us41242/urban-healthcare-accessibility.git](https://github.com/us41242/urban-healthcare-accessibility.git)