from utils.logger import get_logger
from utils.custom_exception import CustomException
from config.path_config import FILE_NAME, OTPUT_DIR
import pandas as pd
import os
from datetime import datetime

logger = get_logger(__name__)

def save_csv_with_datetime(df, prefix=FILE_NAME):
    """
    Save a DataFrame to a CSV file with current date and time in the filename.

    Args:
        df (pd.DataFrame): The DataFrame to save.
        prefix (str): Prefix for the filename. Default is 'data'.

    Returns:
        str: The full filename of the saved CSV.
    """
    try:
        # Create the output directory if it doesn't exist
        if not os.path.exists(OTPUT_DIR):
            os.makedirs(OTPUT_DIR)
            logger.info(f"Created directory: {OTPUT_DIR}")

        now = datetime.now()
        timestamp = now.strftime("%Y-%m-%d-%H-%M-%S")
        filename = f"{prefix}_{timestamp}.csv"
        full_path = os.path.join(OTPUT_DIR, filename)

        df.to_csv(full_path, index=False)
        logger.info(f"CSV file successfully saved as: {full_path}")
        return full_path

    except Exception as e:
        logger.error("Failed to save CSV file.")
        raise CustomException(f"Error saving CSV: {e}")