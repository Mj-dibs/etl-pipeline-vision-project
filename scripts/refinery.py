import pandas as pd
import boto3
import io
import os

def transform_data(df):
    """The Transformation Logic"""
    print("Starting Transformation....")

    # Clean whitespaces from string colums using .map
    df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

    # Fix date format
    df['timestamp'] = pd.to_datetime(df['timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')

    # PII / Security
    # Preparing to be used for next project
    df['event_severity'] = df['confidence_score'].apply(lambda x: 'High' if x > 0.8 else 'Low')

    # Drop rows with critical missing data
    df.dropna(subset=['event_id'], inplace=True)

    return df

def run_pipeline(source_type='local', bucket_name=None, file_key=None):
    """
    Hybrid Pipeline: Handles local files or AWS S3 buckets
    """
    if source_type == 's3':
        s3 = boto3.client('s3')
        print(f"Fetching from S3: {bucket_name}/{file_key}")
        response = s3.get_object(Bucket=bucket_name, Key=file_key)
        raw_df = pd.read_csv(io.BytesIO(response['Body'].read()))
    else:
        print("Reading from local filesystem (WSL)...")
        raw_df = pd.read_csv("data/raw/monitoring_log.csv")

    # Execute transformation
    clean_df = transform_data(raw_df)

    if source_type == 's3':
        # Load as Parquet
        buffer = io.BytesIO()
        clean_df.to_parquet(buffer, engine='pyarrow')
        output_key = f"processed/{file_key.replace('.csv', '.parquet')}"
        s3.put_object(Bucket=bucket_name, Key=output_key, Body=buffer.getvalue())
        print(f"Successfully Uploaded Parquet to S3: {Output_key}")
    else:
        # Load locally as Parquet
        output_path = "data/processed/cleaned_logs.parquet"
        clean_df.to_parquet(output_path, engine='pyarrow')
        print(f"Success! Local Parquet saved to {output_path}")

if __name__ == "__main__":
    run_pipeline(source_type='local')

