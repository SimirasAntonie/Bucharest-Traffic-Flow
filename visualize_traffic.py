import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

DB_USER = 'user'
DB_PASS = 'password'
DB_HOST = 'localhost'
DB_PORT = '5432'
DB_NAME = 'database_name'

engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

print("Extracting aggregated data from PostgreSQL...")

query = """
    SELECT 
        EXTRACT(HOUR FROM sourceupdated) AS hour_of_day,
        AVG(jamfactor) AS avg_jam_factor,
        AVG(speed_mps) * 3.6 AS avg_speed_kmh 
    FROM bucharesttraffic
    WHERE confidence >= 0.7
    GROUP BY EXTRACT(HOUR FROM sourceupdated)
    ORDER BY hour_of_day;
"""

df = pd.read_sql(query, engine)

print("Generating chart...")

plt.style.use('ggplot')
fig, ax1 = plt.subplots(figsize=(12, 6))

color1 = '#e63946'
ax1.set_xlabel('Hour of Day (0-23)', fontsize=12, fontweight='bold')
ax1.set_ylabel('Jam Factor (0-10)', color=color1, fontsize=12, fontweight='bold')
bars = ax1.bar(df['hour_of_day'], df['avg_jam_factor'], color=color1, alpha=0.7, label='Jam Factor')
ax1.tick_params(axis='y', labelcolor=color1)
ax1.set_xticks(range(0, 24))

ax2 = ax1.twinx()  

color2 = '#1d3557'
ax2.set_ylabel('Average Speed (km/h)', color=color2, fontsize=12, fontweight='bold')
line = ax2.plot(df['hour_of_day'], df['avg_speed_kmh'], color=color2, marker='o', linewidth=3, label='Speed (km/h)')
ax2.tick_params(axis='y', labelcolor=color2)

plt.title('Bucharest Traffic Analysis: Rush Hour vs. Speed', fontsize=16, fontweight='bold', pad=20)
fig.tight_layout()

output_file = 'bucharest_traffic_insights.png'
plt.savefig(output_file, dpi=300)
print(f"Chart saved successfully: {output_file}")