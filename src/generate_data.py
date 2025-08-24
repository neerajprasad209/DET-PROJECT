from utils.custom_exception import CustomException
from utils.logger import get_logger
import sys
import numpy as np
import pandas as pd

logger = get_logger(__name__)

def generate_synthetic_health_data(n_samples, fit_ratio, not_fit_ratio, random_state=42):
    try:
        logger.info("Starting synthetic health data generation...")
        
        np.random.seed(random_state)

        # --- Numerical Features ---
        logger.info("Generating numerical features: age, height, weight...")
        age = np.random.randint(18, 70, n_samples)
        height_cm = np.random.normal(170, 10, n_samples).astype(int)
        weight_kg = np.random.normal(70, 15, n_samples).astype(int)

        logger.info("Adding outliers in weight column...")
        n_outliers = int(0.02 * n_samples)
        outlier_indices = np.random.choice(n_samples, n_outliers, replace=False)
        weight_kg[outlier_indices] = np.random.choice([20, 200, 250], n_outliers)

        logger.info("Generating heart rate and blood pressure features...")
        heart_rate = np.random.normal(70, 10, n_samples)
        blood_pressure = np.random.normal(120, 15, n_samples)

        logger.info("Generating sleep_hours with missing values...")
        sleep_hours = np.random.normal(7, 1.5, n_samples)
        sleep_hours[sleep_hours < 0] = 0
        missing_idx = np.random.choice(n_samples, int(0.08 * n_samples), replace=False)
        sleep_hours[missing_idx] = np.nan

        logger.info("Generating nutrition_quality and activity_index features...")
        nutrition_quality = np.clip(np.random.normal(5, 2, n_samples), 0, 10)
        activity_index = np.clip(np.random.normal(3, 1, n_samples), 1, 5)

        # --- Mixed / Categorical ---
        logger.info("Generating mixed/categorical features: smokes and gender...")
        smokes = np.random.choice([0, 1, "yes", "no"], n_samples, p=[0.25, 0.25, 0.25, 0.25])
        gender = np.random.choice(['M', 'F'], n_samples)

        # --- Target Variable (is_fit) ---
        logger.info("Calculating fitness score and generating target variable...")
        fitness_score = (
            -0.02 * (age - 30) +
            -0.05 * (heart_rate - 70) +
            -0.03 * (blood_pressure - 120) +
            0.1 * (nutrition_quality - 5) +
            0.2 * (activity_index - 3) +
            np.random.normal(0, 1, n_samples)
        )

        prob_fit = 1 / (1 + np.exp(-fitness_score))
        cutoff = np.quantile(prob_fit, 1 - fit_ratio)
        is_fit = (prob_fit > cutoff).astype(int)

        # --- Assemble DataFrame ---
        logger.info("Assembling final DataFrame...")
        df = pd.DataFrame({
            "age": age,
            "height_cm": height_cm,
            "weight_kg": weight_kg,
            "heart_rate": heart_rate.round(1),
            "blood_pressure": blood_pressure.round(1),
            "sleep_hours": np.round(sleep_hours, 1),
            "nutrition_quality": nutrition_quality.round(1),
            "activity_index": activity_index.round(1),
            "smokes": smokes,
            "gender": gender,
            "is_fit": is_fit
        })

        logger.info(f"Data generation complete. Generated {n_samples} rows.")
        return df
    except Exception as e:
        logger.info(f"Error in generate_synthetic_health_data: {e}")
        raise CustomException(e, sys)