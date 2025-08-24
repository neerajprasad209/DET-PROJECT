from utils.logger import get_logger
from utils.custom_exception import CustomException
from utils.common_function import save_csv_with_datetime
from src.generate_data import generate_synthetic_health_data
from src.upload_csv_to_gcp import upload_latest_csv_to_gcp
from config.path_config import bucket_name, OTPUT_DIR
import numpy as np
import pandas as pd

logger = get_logger(__name__)


def main():
    try:
        # Randomly generate number of samples between 400 and 500
        n_samples = np.random.randint(400, 501)
        
        # Randomly generate fit ratio between 0.4 and 0.6
        fit_ratio = np.random.uniform(0.4, 0.6)
        
        # Automatically set not_fit_ratio = 1 - fit_ratio
        not_fit_ratio = 1 - fit_ratio

        logger.info(f"Randomly selected parameters -> n_samples: {n_samples}, fit_ratio: {fit_ratio:.2f}, not_fit_ratio: {not_fit_ratio:.2f}")

        # Generate synthetic health data
        df = generate_synthetic_health_data(
            n_samples=n_samples,
            fit_ratio=fit_ratio,
            not_fit_ratio=not_fit_ratio
        )

        logger.info(f"Generated dataset shape: {df.shape}")
        logger.info(f"Target distribution:\n{df['is_fit'].value_counts(normalize=True)}")

        # Save dataset to CSV
        filename = save_csv_with_datetime(df)
        logger.info(f"Dataset saved successfully as {filename}")

        # destination_blob_name = f"{destination_blob_name}_{filename}"
        upload_latest_csv_to_gcp(output_dir=OTPUT_DIR, bucket_name=bucket_name, destination_blob_prefix="")

    except Exception as e:
        logger.error("Failed to generate and save synthetic health data.")
        raise CustomException(f"Main function error: {e}")


if __name__ == "__main__":
    main()
