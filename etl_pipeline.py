import pandas as pd
import numpy as np

df = pd.read_csv('motor.csv')

df.head()

df.columns

df.info()

df.describe()

df.isnull().sum()

# Dropping a non-critical column with many missing values
new_df = df.drop(columns=['OFF STREET NAME'])


new_df.isnull().sum()

df.count()

# Dropping rows with few missing values
new_df.dropna(axis=0,subset=['NUMBER OF PERSONS INJURED', 'NUMBER OF PERSONS KILLED', 'CONTRIBUTING FACTOR VEHICLE 1', 'VEHICLE TYPE CODE 1'], inplace=True)

new_df.isnull().sum()

#filling location data missing values with 'UNKNOWN' or 0 for numerical values as they are critical for analysis
new_df.fillna({'BOROUGH': 'UNKNOWN', 'ZIP CODE': 'UNKNOWN', 'LATITUDE': 0, 'LONGITUDE': 0, 'LOCATION': 'UNKNOWN', 'ON STREET NAME': 'UNKNOWN', 'CROSS STREET NAME': 'UNKNOWN'}, inplace=True)

new_df.isnull().sum()

# Remaining null values are most likely from single vehicle crashes so I will fill them with "no second vehicle" and so on
new_df.fillna({'CONTRIBUTING FACTOR VEHICLE 2': 'NO SECOND VEHICLE', 'CONTRIBUTING FACTOR VEHICLE 3': 'NO THIRD VEHICLE', 'CONTRIBUTING FACTOR VEHICLE 4': 'NO FOURTH VEHICLE', 'CONTRIBUTING FACTOR VEHICLE 5': 'NO FIFTH VEHICLE', 'VEHICLE TYPE CODE 2': 'NO SECOND VEHICLE', 'VEHICLE TYPE CODE 3': 'NO THIRD VEHICLE', 'VEHICLE TYPE CODE 4': 'NO FOURTH VEHICLE', 'VEHICLE TYPE CODE 5': 'NO FIFTH VEHICLE'}, inplace=True)

new_df.isnull().sum()

new_df

new_df.info()


new_df['CRASH DATE'] = pd.to_datetime(new_df['CRASH DATE'])
new_df['CRASH TIME'] = pd.to_datetime(new_df['CRASH TIME'], format='%H:%M').dt.time
new_df['NUMBER OF PERSONS INJURED'] = new_df['NUMBER OF PERSONS INJURED'].astype('Int64')
new_df['NUMBER OF PERSONS KILLED'] = new_df['NUMBER OF PERSONS KILLED'].astype('Int64')
new_df['BOROUGH'] = new_df['BOROUGH'].astype('category')
new_df['ZIP CODE'] = new_df['ZIP CODE'].astype('category')
new_df['ON STREET NAME'] = new_df['ON STREET NAME'].astype('category')
new_df['CROSS STREET NAME'] = new_df['CROSS STREET NAME'].astype('category')
new_df['CONTRIBUTING FACTOR VEHICLE 1'] = new_df['CONTRIBUTING FACTOR VEHICLE 1'].astype('category')
new_df['CONTRIBUTING FACTOR VEHICLE 2'] = new_df['CONTRIBUTING FACTOR VEHICLE 2'].astype('category')
new_df['CONTRIBUTING FACTOR VEHICLE 3'] = new_df['CONTRIBUTING FACTOR VEHICLE 3'].astype('category')
new_df['CONTRIBUTING FACTOR VEHICLE 4'] = new_df['CONTRIBUTING FACTOR VEHICLE 4'].astype('category')
new_df['CONTRIBUTING FACTOR VEHICLE 5'] = new_df['CONTRIBUTING FACTOR VEHICLE 5'].astype('category')
new_df['VEHICLE TYPE CODE 1'] = new_df['VEHICLE TYPE CODE 1'].astype('category')
new_df['VEHICLE TYPE CODE 2'] = new_df['VEHICLE TYPE CODE 2'].astype('category')
new_df['VEHICLE TYPE CODE 3'] = new_df['VEHICLE TYPE CODE 3'].astype('category')
new_df['VEHICLE TYPE CODE 4'] = new_df['VEHICLE TYPE CODE 4'].astype('category')
new_df['VEHICLE TYPE CODE 5'] = new_df['VEHICLE TYPE CODE 5'].astype('category')
 





new_df.info()

df['BOROUGH'] = df['BOROUGH'].str.strip().str.title()
new_df['BOROUGH'] = new_df['BOROUGH'].str.strip().str.title()
df['BOROUGH'] = df['BOROUGH'].replace('0', 'UNKNOWN')
new_df['BOROUGH'] = new_df['BOROUGH'].replace('0', 'UNKNOWN')  
df['BOROUGH'] = df['BOROUGH'].replace('Unspecified', 'UNKNOWN')
new_df['BOROUGH'] = new_df['BOROUGH'].replace('Unspecified', 'UNKNOWN')
print(new_df['BOROUGH'].value_counts())
print(new_df['BOROUGH'].unique())
print(df['BOROUGH'].value_counts())
print(df['BOROUGH'].unique())

# filtering by age
adults = new_df[new_df['NUMBER OF PERSONS INJURED'] >= 18]
adults.head()


adults.info()

"""
Adults are more likely to be involved in accidents due to their higher presence on the roads,
whether as drivers or pedestrians.
"""

# filtering by borrow
manhattan_accidents = new_df[new_df['BOROUGH'] == 'Manhattan']
manhattan_accidents.head()

manhattan_accidents.info()

"""
Manhattan is known for its high population density,extensive road network, and significant vehicular traffic,
so it is expected to have a high number of accidents.
"""

# total injured by borough
total_injured_by_borough = new_df.groupby('BOROUGH')['NUMBER OF PERSONS INJURED'].sum()
total_injured_by_borough

#  pivot table for inured by borough
total_injured_by_borough_df = total_injured_by_borough.reset_index()
total_injured_by_borough_df


collisions_per_year = new_df['CRASH DATE'].dt.year.value_counts().sort_index()
collisions_per_year


collisions_per_year_df = collisions_per_year.reset_index()
collisions_per_year_df

correlation_matrix = new_df[['NUMBER OF PERSONS INJURED', 'NUMBER OF PERSONS KILLED']].corr()
correlation_matrix

# in numpy
np.corrcoef(new_df['NUMBER OF PERSONS INJURED'], new_df['NUMBER OF PERSONS KILLED'])


# for numerical columns
new_df.describe()

# Top contributing factors
new_df['CONTRIBUTING FACTOR VEHICLE 1'].value_counts().head()


# percentage of crashes with injuries
percentage_with_injuries = (new_df['NUMBER OF PERSONS INJURED'] > 0).mean() * 100
percentage_with_injuries

# raw dataframe to json
df.to_json('collisions_raw.json', orient='records', lines=True)

# exporting cleaned dataframe to json
new_df.to_json('motor_cleaned.json', orient='records', lines=True)


# there was an error here so I fixed it by converting categorical columns to string
# cleaned dataframe to parquet

categorical_columns = ['BOROUGH', 'ZIP CODE', 'ON STREET NAME', 'CROSS STREET NAME',
                      'CONTRIBUTING FACTOR VEHICLE 1', 'CONTRIBUTING FACTOR VEHICLE 2',
                      'CONTRIBUTING FACTOR VEHICLE 3', 'CONTRIBUTING FACTOR VEHICLE 4',
                      'CONTRIBUTING FACTOR VEHICLE 5', 'VEHICLE TYPE CODE 1',
                      'VEHICLE TYPE CODE 2', 'VEHICLE TYPE CODE 3', 'VEHICLE TYPE CODE 4',
                      'VEHICLE TYPE CODE 5']

export_df = new_df.copy()
for col in categorical_columns:
    export_df[col] = export_df[col].astype(str)

export_df.to_parquet('collisions_cleaned.parquet')

# raw dataframe to parquet

parquet_df = df.copy()
for col in categorical_columns:
    parquet_df[col] = parquet_df[col].astype(str)
parquet_df.to_parquet('collisions_raw.parquet')
