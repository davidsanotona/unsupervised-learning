# Jakarta Spatial District Clustering
Spatially Constrained Clustering (SKATER) for Regional Infrastructure Planning
## Executive Summary
This project applies Unsupervised Machine Learning to Jakarta’s administrative districts to identify contiguous clusters based on demographic and infrastructure signals. Unlike standard clustering (e.g., K-Means), this model uses the SKATER (Spatial 'K'luster Analysis by Tree Edge Removal) algorithm to ensure that all resulting clusters are geographically connected.This methodology is vital for Danantara to define logical planning units for large-scale investments in transportation, energy grids, and public services.
## Technical Methodology
- Spatial WeightsBuilt using Rook Contiguity to model district adjacency.Feature SetPopulation density, road network intensity, and building footprint volume.
- Validation Evaluated via Silhouette Scores and Spatial Coherence metrics.
- Tech Stack Geopandas, PySAL/spopt, OSMnx, and Scikit-Learn.

## Strategic Impact 
- Infrastucture Optimization: Identifies districts that share similar socio-economic profiles for unified utility rollout.
- Logistics Planning: Groups districts into contiguous zones to minimize supply chain fragmentation.Policy Design: Provides a data-driven basis for regional administrative boundaries and resource allocation.