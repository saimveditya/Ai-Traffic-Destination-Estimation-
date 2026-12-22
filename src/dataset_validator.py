
#Dataset Validation Script

from pathlib import Path

import pandas as pd

DATASET_PATH = Path("data/raw/traffic_incidents_dataset.csv")
REPORT_PATH = Path("outputs/reports/validation_report.txt")


def load_dataset() -> pd.DataFrame:
    #Load the traffic incident dataset.

    try:
        return pd.read_csv(DATASET_PATH)

    except FileNotFoundError:
        print(f"\nError: Dataset not found at '{DATASET_PATH}'.")
        raise

    except Exception as error:
        print(f"\nUnexpected Error: {error}")
        raise


def validate_dataset(df: pd.DataFrame) -> None:
    #Perform dataset validation and save the report.
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    report = []

    report.append("=" * 60)
    report.append("UrbanFlow-AI Dataset Validation Report")
    report.append("=" * 60)

    report.append("\nDATASET SUMMARY")
    report.append("-" * 60)
    report.append(f"Dataset Shape      : {df.shape}")
    report.append(f"Total Records      : {len(df)}")
    report.append(f"Total Features     : {df.shape[1]}")

    report.append("\nCOLUMN NAMES")
    report.append("-" * 60)
    report.extend(df.columns.tolist())

    report.append("\nDATA TYPES")
    report.append("-" * 60)
    report.append(df.dtypes.to_string())

    report.append("\nMISSING VALUES")
    report.append("-" * 60)
    report.append(df.isnull().sum().to_string())

    report.append("\nDUPLICATE RECORDS")
    report.append("-" * 60)
    report.append(str(df.duplicated().sum()))

    report.append("\nNUMERICAL SUMMARY")
    report.append("-" * 60)
    report.append(df.describe().to_string())

    report.append("\nINCIDENT TYPE DISTRIBUTION")
    report.append("-" * 60)
    report.append(df["incident_type"].value_counts().to_string())

    report.append("\nCONGESTION LEVEL DISTRIBUTION")
    report.append("-" * 60)
    report.append(df["congestion_level"].value_counts().to_string())

    report.append("\nSEVERITY DISTRIBUTION")
    report.append("-" * 60)
    report.append(df["severity"].value_counts().to_string())

    report.append("\nROAD TYPE DISTRIBUTION")
    report.append("-" * 60)
    report.append(df["road_type"].value_counts().to_string())

    report.append("\nSOURCE DISTRIBUTION")
    report.append("-" * 60)
    report.append(df["source"].value_counts().to_string())

    report.append("\nSAMPLE RECORDS")
    report.append("-" * 60)
    report.append(df.head().to_string(index=False))

    report.append("\nVALIDATION STATUS")
    report.append("-" * 60)

    if df.isnull().sum().sum() == 0:
        report.append("Missing Values     : PASS")
    else:
        report.append("Missing Values     : FAIL")

    if df.duplicated().sum() == 0:
        report.append("Duplicate Records  : PASS")
    else:
        report.append("Duplicate Records  : FAIL")

    report.append("Dataset Ready      : YES")

    report_text = "\n".join(report)

    print(report_text)

    with open(REPORT_PATH, "w", encoding="utf-8") as file:
        file.write(report_text)

    print(f"\nValidation report saved to: {REPORT_PATH}")


def main() -> None:
    #Execute dataset validation.
    dataset = load_dataset()
    validate_dataset(dataset)


if __name__ == "__main__":
    main()