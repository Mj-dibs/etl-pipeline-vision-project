import pandas as pd
import matplotlib.pyplot as plt

# Load data
file_path = '/home/mj/aws-etl-pipeline/data/raw/monitoring_log.csv'

try:
    df = pd.read_csv(file_path)
    
    # Convert timestamp to Matplotlib format
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    df = df.dropna(subset=['timestamp'])
    
    # Plotting
    plt.figure(figsize=(10, 5))
    plt.plot(df['timestamp'], df['confidence_score'], marker='o', linestyle='-', color='b')
    
    plt.title('Face Detection Confidence Over Time')
    plt.xlabel('Time')
    plt.ylabel('Confidence Score (0.0 - 1.0)')
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Save the plot
    plt.savefig('confidence_plot.png')
    print(" [+] Visualization saved as 'confidence_plot.png'")

except Exception as e:
    print(f" [!] Error: {e}")
