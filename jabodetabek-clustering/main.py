from models.spatial_clustering import SpatialClusterEngine

def run_spatial_pipeline():
    engine = SpatialClusterEngine(n_clusters=7)

    # 1. Merge GeoJSON and Excel/CSV 
    print("Merging Spatial Boundaries with Demographic Data...")
    master_gdf = engine.prepare_master_gdf(
        geojson_path='data/district_used.geojson',
        excel_path='data/Raw Data Clustering.xlsx'
    )

    # 2. Define features for cluster analysis 
    features = [
        'Population', 
        'Population Density per Squared KM', 
        'District Area Size Squared KM'
    ]

    # 3. Run SKATER Clustering 
    print("Starting Spatially Constrained Clustering...")
    clustered_gdf = engine.run_clustering(master_gdf, features)

    # 4. Save Output
    clustered_gdf.to_file('output/jakarta_planning_zones.geojson', driver='GeoJSON')
    print("Success! Zones saved to output/ folder.")

if __name__ == "__main__":
    run_spatial_pipeline()