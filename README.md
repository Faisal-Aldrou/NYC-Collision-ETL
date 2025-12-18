Project Title: NYC Collision Data ETL Pipeline

Overview An automated data pipeline designed to ingest raw NYC Motor Vehicle Collision data (over 1M+ rows), perform data validation and cleaning, and export optimized datasets for downstream analytics.

Key Technical Features

Robust Error Handling: Automatically handles mixed-type inference warnings during ingestion.

Imputation Strategy: Implements domain-specific logic to infer missing vehicle data (e.g., assuming NaN in "Vehicle 2" implies a single-car accident).

Optimization: Converts raw CSVs into Parquet format, reducing file size and improving read-speeds for big data applications.

Data Integrity: Standardizes inconsistent string entries (e.g., "BROOKLYN" vs "Brooklyn " vs "Unspecified").
