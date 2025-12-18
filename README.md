Project Title: NYC Collision Data ETL Pipeline

Overview An automated data pipeline designed to ingest raw NYC Motor Vehicle Collision data (over 1M+ rows), perform data validation and cleaning, and export optimized datasets for downstream analytics.

Key Technical Features

Robust Error Handling: Automatically handles mixed-type inference warnings during ingestion.

Imputation Strategy: Implements domain-specific logic to infer missing vehicle data (e.g., assuming NaN in "Vehicle 2" implies a single-car accident).

Optimization: Converts raw CSVs into Parquet format, reducing file size and improving read-speeds for big data applications.

Data Integrity: Standardizes inconsistent string entries (e.g., "BROOKLYN" vs "Brooklyn " vs "Unspecified").
## Data Dictionary
The dataset consists of the following fields describing each collision event:

| Column Name | Type | Description |
| :--- | :--- | :--- |
| `CRASH_DATE` | Datetime | The full date the collision occurred. |
| `CRASH_TIME` | Time | The local time the collision occurred. |
| `BOROUGH` | Categorical | The NYC borough where the collision took place (e.g., Brooklyn, Queens). |
| `ZIP CODE` | Categorical | The 5-digit postal code for the collision location. |
| `LATITUDE` | Numerical | The north-south coordinate of the collision. |
| `LONGITUDE` | Numerical | The east-west coordinate of the collision. |
| `LOCATION` | Object | A combined field of latitude and longitude coordinates. |
| `ON STREET NAME` | Categorical | The name of the street where the collision occurred. |
| `CROSS STREET NAME` | Categorical | The name of the nearest intersecting street. |
| `NUMBER OF PERSONS INJURED` | Numerical | Count of all people injured in the collision. |
| `NUMBER OF PERSONS KILLED` | Numerical | Count of all people killed in the collision. |
| `CONTRIBUTING FACTOR VEHICLE 1` | Categorical | The primary reason for the collision (attributed to Vehicle 1). |
| `VEHICLE TYPE CODE 1` | Categorical | The type of the first vehicle involved (e.g., Sedan, Truck). |
| `COLLISION_ID` | Identifier | A unique identification number for each collision record. |
