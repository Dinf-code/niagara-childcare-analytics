from pathlib import Path

import pandas as pd


INPUT_FILE = "clean_niagara_childcare_data.csv"
OUTPUT_FILE = "niagara_childcare_with_targets.csv"


PRIORITY_TARGETS = {
    "Grimsby": [
        "Grimsby Beach"
    ],
    "Lincoln": [
        "Beamsville"
    ],
    "Niagara Falls": [
        "Beaverdams",
        "Drummond / Victoria",
        "Stamford",
        "Westlane"
    ],
    "St. Catharines": [
        "Downtown / Haig Area",
        "Facer / Cushman",
        "Merritton"
    ],
    "Thorold": [
        "Thorold Proper"
    ],
    "Pelham": [
        "Fonthill"
    ],
    "Port Colborne": [
        "Humberstone / Stonebridge"
    ],
    "Welland": [
        "Eastdale / Cordage",
        "South Pelham / Chippawa Park",
        "Woodlawn / Seaway"
    ]
}


CITY_TO_MUNICIPALITY = {
    "Grimsby": "Grimsby",

    "Beamsville": "Lincoln",
    "Vineland": "Lincoln",
    "Jordan": "Lincoln",
    "Jordan Station": "Lincoln",

    "Niagara Falls": "Niagara Falls",

    "St. Catharines": "St. Catharines",
    "St Catharines": "St. Catharines",
    "St. Catharnies": "St. Catharines",
    "St Catharnies": "St. Catharines",

    "Thorold": "Thorold",

    "Fonthill": "Pelham",
    "Fenwick": "Pelham",
    "Pelham": "Pelham",

    "Port Colborne": "Port Colborne",
    "Welland": "Welland",

    "Fort Erie": "Fort Erie",
    "Crystal Beach": "Fort Erie",
    "Ridgeway": "Fort Erie",
    "Stevensville": "Fort Erie",

    "Smithville": "West Lincoln",
    "West Lincoln": "West Lincoln",

    "Wainfleet": "Wainfleet",

    "Niagara-On-The-Lake": "Niagara-on-the-Lake",
    "Niagara On The Lake": "Niagara-on-the-Lake",
    "Virgil": "Niagara-on-the-Lake",
    "Queenston": "Niagara-on-the-Lake",

    "Caistor Centre": "West Lincoln",
"St. Anns": "West Lincoln",
"St. David'S": "Niagara-on-the-Lake",
"St. David's": "Niagara-on-the-Lake"
}


def clean_city_name(value):
    if pd.isna(value):
        return pd.NA

    city = str(value).strip().title()

    corrections = {
    "St Catharines": "St. Catharines",
    "St.Catharines": "St. Catharines",
    "St. Catharnies": "St. Catharines",
    "St Catharnies": "St. Catharines",
    "Welland Ont": "Welland",
    "Grimbsy": "Grimsby",
    "Niagara-On-The-Lake": "Niagara-on-the-Lake",
    "Niagara On The Lake": "Niagara-on-the-Lake"
}

    return corrections.get(city, city)


def determine_municipality(city):
    if pd.isna(city):
        return pd.NA

    return CITY_TO_MUNICIPALITY.get(city, city)


def join_neighbourhoods(value):
    if isinstance(value, list):
        return " | ".join(value)

    return pd.NA


def count_neighbourhoods(value):
    if isinstance(value, list):
        return len(value)

    return 0


def add_target_columns():
    print("--- Adding Priority Target Columns ---")

    input_path = Path(INPUT_FILE)

    if not input_path.exists():
        raise FileNotFoundError(
            f"Could not find '{INPUT_FILE}'. "
            "Run clean_data.py first."
        )

    # Load cleaned Niagara file
    df = pd.read_csv(input_path)

    original_row_count = len(df)

    print(
        f"Loaded {df.shape[0]} rows and "
        f"{df.shape[1]} columns."
    )

    # Recalculate the licence-status columns as a safeguard
    df["licence_status_clean"] = (
        df["licence_status"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.lower()
    )

    active_statuses = {
        "active",
        "issued",
        "licensed"
    }

    df["is_active_program"] = (
        df["licence_status_clean"]
        .isin(active_statuses)
        .astype(int)
    )

    # Clean city names
    df["city_clean"] = (
        df["city"]
        .apply(clean_city_name)
    )

    # Convert communities into their municipalities
    df["municipality_name_clean"] = (
        df["city_clean"]
        .apply(determine_municipality)
    )

    # Find priority neighbourhoods for each municipality
    target_lists = (
        df["municipality_name_clean"]
        .map(PRIORITY_TARGETS)
    )

    df["priority_neighbourhoods"] = (
        target_lists
        .apply(join_neighbourhoods)
    )

    # Flag priority-growth municipalities
    df["is_priority_growth_municipality"] = (
        df["municipality_name_clean"]
        .isin(PRIORITY_TARGETS.keys())
        .astype(int)
    )

    # Count priority neighbourhoods
    df["number_of_priority_neighbourhoods"] = (
        target_lists
        .apply(count_neighbourhoods)
    )

    # Confirm no rows were duplicated
    if len(df) != original_row_count:
        raise ValueError(
            "The row count changed while adding targets."
        )

    # Display verification
    print("\nLicence status counts:")
    print(
        df["licence_status_clean"]
        .value_counts(dropna=False)
    )

    print("\nCorrected active-program flag:")
    print(
        df["is_active_program"]
        .value_counts(dropna=False)
        .sort_index()
    )

    print("\nPriority municipality flag:")
    print(
        df["is_priority_growth_municipality"]
        .value_counts(dropna=False)
        .sort_index()
    )

    # Export final Power BI file
    df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n--- Target Enrichment Complete ---")
    print(f"Created: {OUTPUT_FILE}")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")


if __name__ == "__main__":
    try:
        add_target_columns()

    except Exception as error:
        print(f"\nError: {error}")