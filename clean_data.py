# Clean the Potomac River file (FlowDB) for Task 2 and save it as a new CSV
from pandas import read_csv

raw_file = './data/flowdb_2/flowdb_2/01646500_1987-01-01_2024-03-01.csv'
clean_file = './data/potomac_clean.csv'

# 1. Read the raw file, only keep the 8 columns below (+ datetime)
#    cfs  = river flow (our pred_column)
#    p01m = rain in the last hour, tmpf = temperature, dwpf = dew point,
#    mslp = air pressure, relh = humidity, sped = wind speed, drct = wind direction
all_attributes = ['cfs', 'p01m', 'tmpf', 'dwpf', 'mslp', 'relh', 'sped', 'drct']
df = read_csv(raw_file, usecols=['datetime'] + all_attributes,
              parse_dates=['datetime'], index_col='datetime')[all_attributes]
print("Raw data:", df.shape)

# 2. Make every row exactly 1 hour apart
#    (some hours are missing, a few are duplicated)
df = df.resample('h').mean()

# 3. Only keep data from 2000 onwards
#    (a whole year is missing between Oct 1993 and Oct 1994)
df = df.loc['2000-01-01':]

# 4. Remove impossible wind speeds (> 100 mph is a sensor error)
df.loc[df['sped'] > 100, 'sped'] = None

print("Missing values before filling:")
print(df.isna().sum())

# 5. Fill missing hours with a straight line between the known values before and after
df = df.interpolate()

print("Missing values after filling:")
print(df.isna().sum())

# 6. Save the clean data
df.to_csv(clean_file)
print("Clean data:", df.shape)
print("Saved to", clean_file)
