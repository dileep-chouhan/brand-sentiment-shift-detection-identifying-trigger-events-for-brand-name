import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
# Generate dates
start_date = datetime(2023, 1, 1)
dates = [start_date + timedelta(days=i) for i in range(180)]
# Generate synthetic data for social media sentiment and events
data = {
    'Date': dates,
    'Sentiment': np.random.normal(loc=0, scale=1, size=180), #Normally distributed sentiment
    'Event': ['None'] * 180 
}
# Simulate some events that impact sentiment
event_dates = [datetime(2023, 2, 15), datetime(2023, 4, 10), datetime(2023, 6, 5), datetime(2023, 7,20)]
event_impacts = [2, -1.5, 1, -0.8] #Positive or negative impact on sentiment
for i, date in enumerate(event_dates):
    idx = next((j for j, d in enumerate(dates) if d == date), None)
    if idx is not None:
        data['Event'][idx] = f'Event {i+1}'
        data['Sentiment'][idx] += event_impacts[i]
        # Simulate lingering effect
        for j in range(idx + 1, min(idx + 15, len(dates))):
            data['Sentiment'][j] += event_impacts[i] * 0.8** (j - idx)
df = pd.DataFrame(data)
df['Date'] = pd.to_datetime(df['Date'])
df['Sentiment'] = df['Sentiment'].clip(-3, 3) #Clip to reasonable bounds
# --- 2. Data Cleaning and Analysis ---
# (In a real-world scenario, this would involve more sophisticated cleaning)
# --- 3. Visualization ---
plt.figure(figsize=(12, 6))
sns.lineplot(x='Date', y='Sentiment', data=df, marker='o', label='Sentiment')
for date, event in zip(event_dates, [f'Event {i+1}' for i in range(len(event_dates))]):
    plt.axvline(date, color='red', linestyle='--', alpha=0.7, label=event if date == event_dates[0] else None)
plt.title('Brand Sentiment Over Time with Trigger Events')
plt.xlabel('Date')
plt.ylabel('Sentiment Score')
plt.legend()
plt.grid(True)
plt.tight_layout()
output_filename = 'brand_sentiment_trend.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
#Further analysis could involve statistical tests to quantify the significance of sentiment shifts around events.