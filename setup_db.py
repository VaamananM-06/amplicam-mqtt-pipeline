import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    user="postgres",
    password="postgres",
    port=5432
)
conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
cursor = conn.cursor()

# Create the database
cursor.execute("CREATE DATABASE amplicam;")
print("Database created!")

conn.close()

# Now connect to the new database and create the table
conn = psycopg2.connect(
    host="localhost",
    user="postgres",
    password="postgres",
    database="amplicam",
    port=5432
)
cursor = conn.cursor()

# Create the table
cursor.execute("""
    CREATE TABLE air_quality (
        id SERIAL PRIMARY KEY,
        timestamp TIMESTAMPTZ DEFAULT NOW(),
        device_id VARCHAR(50),
        pm25 FLOAT, pm10 FLOAT, co2 FLOAT, co FLOAT,
        no2 FLOAT, so2 FLOAT, o3 FLOAT, temperature FLOAT,
        humidity FLOAT, pressure FLOAT, wind_speed FLOAT,
        wind_direction FLOAT, noise FLOAT, uv_index FLOAT,
        voc FLOAT, aqi FLOAT, visibility FLOAT, rain FLOAT,
        light FLOAT, battery FLOAT
    );
""")

conn.commit()
print("Table created!")
conn.close()
