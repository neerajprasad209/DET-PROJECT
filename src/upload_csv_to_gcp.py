from google.cloud import storage
from utils.logger import get_logger
from utils.custom_exception import CustomException
from config.path_config import LOGS_DIR, secret_path
import os
import glob

logger = get_logger(__name__)

def upload_latest_csv_to_gcp(output_dir, bucket_name, destination_blob_prefix):
    """
    Uploads the latest CSV file from the specified directory to a GCP bucket.
    
    Args:
        output_dir (str): Directory containing CSV files.
        bucket_name (str): GCP bucket name.
        destination_blob_prefix (str): Optional folder prefix in the bucket.
        
    Returns:
        str: GCP URI of the uploaded file.
    """
    try:
        # Find the latest CSV file
        csv_files = glob.glob(os.path.join(output_dir, "*.csv"))
        if not csv_files:
            raise CustomException(f"No CSV files found in {output_dir}")

        latest_file = max(csv_files, key=os.path.getctime)
        logger.info(f"Latest CSV found: {latest_file}")

        # Initialize GCP client
        client = storage.Client.from_service_account_json(secret_path)
        bucket = client.bucket(bucket_name)
        
        # Destination path in bucket
        filename = os.path.basename(latest_file)
        destination_blob_name = os.path.join(destination_blob_prefix, filename) if destination_blob_prefix else filename

        # Upload the file
        blob = bucket.blob(destination_blob_name)
        blob.upload_from_filename(latest_file)
        
        gcp_uri = f"gs://{bucket_name}/{destination_blob_name}"
        logger.info(f"CSV uploaded successfully to GCP: {gcp_uri}")
        return gcp_uri

    except Exception as e:
        logger.error("Failed to upload CSV to GCP.")
        raise CustomException(f"Error uploading CSV to GCP: {e}")
