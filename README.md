# DET Project - Synthetic Health Data Generator

A Python application that generates synthetic health data and uploads it to Google Cloud Storage for data engineering and machine learning purposes.

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Reference](#api-reference)
- [Project Structure](#project-structure)
- [Developer Guide](#developer-guide)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## Overview

The DET Project is a data engineering tool that generates realistic synthetic health datasets with configurable parameters. It creates datasets with various health metrics, introduces realistic data quality issues (outliers, missing values), and automatically uploads the generated data to Google Cloud Storage.

### Key Features
- **Synthetic Data Generation**: Creates realistic health datasets with 10+ features
- **Data Quality Simulation**: Introduces outliers and missing values for realistic scenarios
- **Cloud Integration**: Automatic upload to Google Cloud Storage
- **Configurable Parameters**: Randomized sample sizes and fitness ratios
- **Comprehensive Logging**: Detailed logging for monitoring and debugging

## Installation

### Prerequisites
- Python 3.12 or higher
- Google Cloud Platform account with Storage API enabled
- Service account key for GCP authentication

### Quick Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd DET_project
   ```

2. **Create virtual environment**
   ```bash
   python -m venv det_env
   # Windows
   det_env\Scripts\activate
   # Linux/Mac
   source det_env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up GCP credentials**
   - Place your service account JSON key in the `secret/` directory
   - Update the path in your environment or code

## Configuration

### Environment Setup

1. **GCP Configuration** (`config/path_config.py`):
   ```python
   bucket_name = "your-gcs-bucket-name"
   destination_blob_name = "your-destination-path"
   ```

2. **Directory Structure**:
   - `output/` - Generated CSV files
   - `logs/` - Application logs
   - `secret/` - GCP service account keys

### Required Dependencies
```
pandas>=2.3.2
numpy>=2.3.2
google-cloud-storage>=3.3.0
```

## Usage

### Basic Usage

Run the main application:
```bash
python main.py
```

The application will:
1. Generate random parameters (400-500 samples, 0.4-0.6 fit ratio)
2. Create synthetic health data
3. Save to timestamped CSV file
4. Upload to Google Cloud Storage

### Generated Data Features

| Feature | Type | Description | Range/Values |
|---------|------|-------------|--------------|
| age | int | Person's age | 18-70 years |
| height_cm | int | Height in centimeters | ~170±10 cm |
| weight_kg | int | Weight in kilograms | ~70±15 kg (with outliers) |
| heart_rate | float | Resting heart rate | ~70±10 bpm |
| blood_pressure | float | Systolic blood pressure | ~120±15 mmHg |
| sleep_hours | float | Daily sleep hours | ~7±1.5 hours (8% missing) |
| nutrition_quality | float | Nutrition score | 0-10 scale |
| activity_index | float | Physical activity level | 1-5 scale |
| smokes | mixed | Smoking status | 0, 1, "yes", "no" |
| gender | str | Gender | "M", "F" |
| is_fit | int | Fitness classification | 0 (not fit), 1 (fit) |

## API Reference

### Core Functions

#### `generate_synthetic_health_data(n_samples, fit_ratio, not_fit_ratio, random_state=42)`
Generates synthetic health dataset with specified parameters.

**Parameters:**
- `n_samples` (int): Number of samples to generate
- `fit_ratio` (float): Proportion of fit individuals (0.0-1.0)
- `not_fit_ratio` (float): Proportion of not-fit individuals (should equal 1-fit_ratio)
- `random_state` (int): Random seed for reproducibility

**Returns:**
- `pandas.DataFrame`: Generated health dataset

**Example:**
```python
from src.generate_data import generate_synthetic_health_data

df = generate_synthetic_health_data(
    n_samples=500,
    fit_ratio=0.6,
    not_fit_ratio=0.4
)
```

#### `upload_latest_csv_to_gcp(output_dir, bucket_name, destination_blob_prefix)`
Uploads the most recent CSV file to Google Cloud Storage.

**Parameters:**
- `output_dir` (str): Directory containing CSV files
- `bucket_name` (str): GCP bucket name
- `destination_blob_prefix` (str): Destination path prefix in bucket

**Returns:**
- `str`: GCS URI of uploaded file

**Example:**
```python
from src.upload_csv_to_gcp import upload_latest_csv_to_gcp

gcs_uri = upload_latest_csv_to_gcp(
    output_dir="output",
    bucket_name="my-bucket",
    destination_blob_prefix="health-data"
)
```

### Utility Functions

#### `save_csv_with_datetime(df)`
Saves DataFrame to timestamped CSV file.

#### `get_logger(name)`
Creates configured logger instance.

#### `CustomException(message, error_detail=None)`
Custom exception class with detailed error information.

## Project Structure

```
DET_project/
├── config/
│   └── path_config.py          # Configuration settings
├── src/
│   ├── __init__.py
│   ├── generate_data.py        # Data generation logic
│   └── upload_csv_to_gcp.py    # GCP upload functionality
├── utils/
│   ├── __init__.py
│   ├── common_function.py      # Shared utilities
│   ├── custom_exception.py     # Custom exception handling
│   └── logger.py              # Logging configuration
├── output/                     # Generated CSV files
├── logs/                       # Application logs
├── secret/                     # GCP credentials
├── main.py                     # Main application entry point
├── requirements.txt            # Python dependencies
├── pyproject.toml             # Project configuration
└── README.md                  # This file
```

## Developer Guide

### Architecture Overview

The application follows a modular architecture:

1. **Data Generation Layer** (`src/generate_data.py`)
   - Creates synthetic health data using statistical distributions
   - Implements realistic correlations between health metrics
   - Introduces data quality issues for testing purposes

2. **Cloud Integration Layer** (`src/upload_csv_to_gcp.py`)
   - Handles GCP authentication and file uploads
   - Manages bucket operations and error handling

3. **Utility Layer** (`utils/`)
   - Logging, exception handling, and common functions
   - Reusable components across the application

### Adding New Features

1. **New Data Features**:
   ```python
   # In generate_data.py
   new_feature = np.random.normal(mean, std, n_samples)
   df['new_feature'] = new_feature
   ```

2. **Custom Data Distributions**:
   ```python
   # Example: Bimodal distribution
   feature = np.concatenate([
       np.random.normal(mean1, std1, n_samples//2),
       np.random.normal(mean2, std2, n_samples//2)
   ])
   ```

### Testing

Run the application with different parameters:
```python
# Test with specific parameters
df = generate_synthetic_health_data(
    n_samples=100,
    fit_ratio=0.5,
    not_fit_ratio=0.5,
    random_state=123
)
```

### Code Style

- Follow PEP 8 conventions
- Use type hints where applicable
- Include docstrings for all functions
- Implement proper error handling

## Troubleshooting

### Common Issues

**1. GCP Authentication Error**
```
Error: Could not automatically determine credentials
```
**Solution**: Ensure service account key is properly placed and GOOGLE_APPLICATION_CREDENTIALS is set.

**2. Missing Dependencies**
```
ModuleNotFoundError: No module named 'google.cloud'
```
**Solution**: Install requirements: `pip install -r requirements.txt`

**3. Permission Denied (GCS)**
```
403 Forbidden: Access denied
```
**Solution**: Verify service account has Storage Admin or Storage Object Admin role.

**4. No CSV Files Found**
```
CustomException: No CSV files found in output
```
**Solution**: Ensure output directory exists and contains CSV files.

### Debugging

Enable detailed logging by checking `logs/` directory for timestamped log files.

### Performance Optimization

- For large datasets (>10k samples), consider chunked processing
- Use vectorized operations with NumPy/Pandas
- Monitor memory usage for very large datasets

## Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit pull request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/

# Format code
black src/ utils/ main.py
```

---

**License**: MIT License
**Version**: 0.1.0
**Author**: DET Project Team
**Last Updated**: 2025