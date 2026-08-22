from pathlib import Path

import pandas as pd


INPUT_FILE = "child_care_facilities_open_data_jul_2026.xlsx"
OUTPUT_FILE = "clean_niagara_childcare_data.csv"


def find_column(columns, possible_names):
    for name in possible_names:
        if name in columns:
            return name

    raise ValueError(
        f"Could not find any of these columns: {possible_names}\n"
        f"Available columns: {list(columns)}"
    )


def clean_niagara_data():
    print("--- Starting Data Cleaning ---")

    input_path = Path(INPUT_FILE)

    if not input_path.exists():
        raise FileNotFoundError(
            f"Could not find '{INPUT_FILE}'. "
            "Make sure it is in the same folder as clean_data.py."
        )

    # Load the original Excel file
    df = pd.read_excel(input_path)

    print(
        f"Original dataset: {df.shape[0]} rows, "
        f"{df.shape[1]} columns."
    )

    # Standardize column names
    df.columns = (
        df.columns
        .astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
        .str.replace(r"[^a-z0-9_]", "", regex=True)
    )

    # Find the regional service-manager column
    cmsm_column = find_column(
        df.columns,
        [
            "cmsm_dssab_name",
            "cmsm_dssab",
            "cmsm",
            "service_manager"
        ]
    )

    # Filter for Niagara
    niagara_df = df[
        df[cmsm_column]
        .fillna("")
        .astype(str)
        .str.contains("Niagara", case=False, na=False)
    ].copy()

    # Remove blank and exact duplicate rows
    niagara_df = niagara_df.dropna(how="all")
    niagara_df = niagara_df.drop_duplicates()

    print(f"Niagara records: {len(niagara_df)}")

    # Find the licence-status column
    status_column = find_column(
        niagara_df.columns,
        [
            "licence_status",
            "license_status",
            "status"
        ]
    )

    # Create a cleaned licence status
    niagara_df["licence_status_clean"] = (
        niagara_df[status_column]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.lower()
    )

    # Explicitly define operational statuses
    active_statuses = {
        "active",
        "issued",
        "licensed"
    }

    # Correct active-program flag
    niagara_df["is_active_program"] = (
        niagara_df["licence_status_clean"]
        .isin(active_statuses)
        .astype(int)
    )

    # Create cleaned program category
    program_type_column = find_column(
        niagara_df.columns,
        [
            "program_type_desc",
            "program_type",
            "facility_type",
            "licence_type",
            "license_type"
        ]
    )

    niagara_df["program_category"] = (
        niagara_df[program_type_column]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.title()
    )

    # Display quality-control results
    print("\nLicence status counts:")
    print(
        niagara_df["licence_status_clean"]
        .value_counts(dropna=False)
    )

    print("\nActive-program flag:")
    print(
        niagara_df["is_active_program"]
        .value_counts(dropna=False)
        .sort_index()
    )

    # Export cleaned file
    niagara_df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n--- Cleaning Complete ---")
    print(f"Created: {OUTPUT_FILE}")
    print(f"Rows: {niagara_df.shape[0]}")
    print(f"Columns: {niagara_df.shape[1]}")


if __name__ == "__main__":
    try:
        clean_niagara_data()

    except Exception as error:
        print(f"\nError: {error}")