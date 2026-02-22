import geopandas as gpd
import pandas as pd
from libpysal.weights import Rook
from spopt.region import Skater
from sklearn.preprocessing import StandardScaler

class SpatialClusterEngine:
    def __init__(self, n_clusters=7):
        self.n_clusters = n_clusters
        self.scaler = StandardScaler()

    def prepare_master_gdf(self, geojson_path, excel_path):
        """
        Merges GeoJSON boundaries with Excel demographic data.
        """
        # 1. Load Data
        gdf = gpd.read_file(geojson_path)
        df = pd.read_excel(excel_path)

        # 2. Standardize Join Keys (District Names)
        gdf['District'] = gdf['District'].str.strip().str.title()
        df['District'] = df['District'].str.strip().str.title()

        # 3. Perform the Attribute Join
        master_gdf = gdf.merge(df, on='District', how='inner')
        
        if master_gdf.empty:
            print("Warning: Join resulted in 0 rows. Check District name consistency.")
        
        return master_gdf

    def run_clustering(self, gdf, features):
        """
        Executes SKATER clustering on the merged GeoDataFrame.
        """
        X_scaled = self.scaler.fit_transform(gdf[features].fillna(0))
        scaled_cols = [f"scaled_{c}" for c in features]
        
        for i, col in enumerate(scaled_cols):
            gdf[col] = X_scaled[:, i]

        # Build weights and solve
        w = Rook.from_dataframe(gdf)
        model = Skater(gdf, w, attrs_name=scaled_cols, n_clusters=self.n_clusters)
        model.solve()
        
        gdf['cluster'] = model.labels_
        return gdf