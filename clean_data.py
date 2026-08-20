from pathlib import Path

import numpy as np
import pandas as pd


INPUT_FILE = "child_care_facilities_open_data_jul_2026.xlsx"
OUTPUT_FILE = "clean_niagara_childcare_data.csv"


def find_column(columns, keywords):
    """Find the first column containing any of the supplied keywords."""
    for keyword in keywords:
        for column in columns:
            if keyword in column:
                return column

    raise ValueError(
        f"Could not find a column matching {keywords}.\n"
        f"Available columns are:\n{list(columns)}"
    )


def preprocess_niagara_data(file_path):
    print("--- Starting Data Preprocessing Pipeline ---")

    # 1. Confirm that the Excel file exists
    input_path = Path(file_path)

    if not input_path.exists():
        raise FileNotFoundError(
            f"Could not find '{file_path}'. "
            "Make sure it is in the same folder as clean_data.py."
        )

    # 2. Load the Excel dataset
    df = pd.read_excel(input_path)

    print(
        f"Successfully loaded {df.shape[0]} rows "
        f"and {df.shape[1]} columns."
    )

    # 3. Standardize column names
    df.columns = (
        df.columns
        .astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
        .str.replace(r"[^a-z0-9_]", "", regex=True)
    )

    print("\nStandardized columns:")
    print(df.columns.tolist())

    # 4. Find the CMSM/DSSAB region column
    cmsm_col = find_column(
        df.columns,
        ["cmsm_dssab", "cmsm", "service_manager"]
    )

    print(f"\nRegion column detected: {cmsm_col}")

    # 5. Filter for Niagara
    niagara_df = df[
        df[cmsm_col]
        .astype(str)
        .str.contains("Niagara", case=False, na=False)
    ].copy()

    print(
        f"Filtered for Niagara Region. "
        f"Remaining records: {len(niagara_df)}"
    )

    if niagara_df.empty:
        raise ValueError(
            "No Niagara records were found. "
            f"Check the values in the '{cmsm_col}' column."
        )

    # 6. Report missing values
    print("\nMissing values by column:")
    missing_values = niagara_df.isna().sum()
    print(missing_values[missing_values > 0])

    # 7. Find and clean the licence-status column
    try:
        status_col = find_column(
            niagara_df.columns,
            ["licence_status", "license_status", "status"]
        )

        niagara_df[status_col] = (
            niagara_df[status_col]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
        )

        niagara_df["is_active_program"] = np.where(
            niagara_df[status_col].str.contains(
                r"active|issued",
                case=False,
                na=False,
                regex=True
            ),
            1,
            0
        )

        print(f"Status column detected: {status_col}")

    except ValueError:
        print("No status column was found. Active-program flag was not created.")

    # 8. Find and clean the program-type column
    try:
        program_type_col = find_column(
            niagara_df.columns,
            ["program_type", "facility_type", "licence_type", "license_type"]
        )

        niagara_df["program_category"] = (
            niagara_df[program_type_col]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
            .str.title()
        )

        print(f"Program-type column detected: {program_type_col}")

    except ValueError:
        print("No program-type column was found. Program category was not created.")

    # 9. Remove completely blank rows and duplicate records
    niagara_df = niagara_df.dropna(how="all")
    niagara_df = niagara_df.drop_duplicates()

    # 10. Export the cleaned Niagara data for Power BI
    niagara_df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

    print(
        f"\n--- Pipeline complete! ---\n"
        f"Clean dataset saved as '{OUTPUT_FILE}'.\n"
        f"Final dataset: {niagara_df.shape[0]} rows and "
        f"{niagara_df.shape[1]} columns."
    )

    return niagara_df


if __name__ == "__main__":
    try:
        clean_df = preprocess_niagara_data(INPUT_FILE)

    except Exception as error:
        print(f"\nError executing pipeline: {error}")