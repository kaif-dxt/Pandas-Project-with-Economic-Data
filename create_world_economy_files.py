import requests
import pandas as pd
import time

# ==========================================
# 1. CONFIGURATION
# ==========================================

print("WORLD ECONOMY DATASET GENERATOR STARTED", flush=True)

BASE_URL = "https://api.worldbank.org/v2"

INDICATORS = {
    "gdp_usd": "NY.GDP.MKTP.CD",
    "export_sales_usd": "NE.EXP.GNFS.CD",
    "import_sales_usd": "NE.IMP.GNFS.CD"
}

START_YEAR = 2015
END_YEAR = 2025
COUNTRY_LIMIT = 100

session = requests.Session()


# ==========================================
# 2. DOWNLOAD DATA
# ==========================================

def download_indicator(name, code):

    print(f"\nDownloading {name}...", flush=True)

    url = f"{BASE_URL}/country/all/indicator/{code}"

    params = {
        "date": f"{START_YEAR}:{END_YEAR}",
        "format": "json",
        "per_page": 20000
    }

    response = session.get(
        url,
        params=params,
        timeout=90
    )

    response.raise_for_status()

    result = response.json()

    if len(result) < 2 or result[1] is None:
        print(f"No data found for {name}", flush=True)
        return pd.DataFrame()

    records = []

    for item in result[1]:

        country = item.get("country", {})
        region = country.get("region", {})

        country_code = item.get("countryiso3code")
        country_name = country.get("value")
        value = item.get("value")
        year = item.get("date")

        # Exclude World Bank aggregates
        if (
            country_code
            and len(country_code) == 3
            and region.get("id") != "NA"
            and value is not None
        ):

            records.append({
                "country_code": country_code,
                "country": country_name,
                name: value,
                f"{name}_year": int(year)
            })

    df = pd.DataFrame(records)

    if df.empty:
        return df

    # Keep latest available observation per country
    df = (
        df.sort_values(
            f"{name}_year",
            ascending=False
        )
        .drop_duplicates(subset="country_code")
    )

    print(
        f"Downloaded {len(df)} countries for {name}",
        flush=True
    )

    return df


# ==========================================
# 3. BUILD DATASET
# ==========================================

def build_dataset():

    print("\nStarting data collection...", flush=True)

    dataframes = {}

    # Download all three indicators
    for name, code in INDICATORS.items():

        dataframes[name] = download_indicator(name, code)

        time.sleep(0.3)

    # GDP is the foundation of the dataset
    df = dataframes["gdp_usd"]

    if df.empty:
        raise ValueError("GDP data could not be retrieved.")

    # Merge exports and imports
    for name in [
        "export_sales_usd",
        "import_sales_usd"
    ]:

        other = dataframes[name]

        if not other.empty:

            other = other.drop(
                columns=["country"],
                errors="ignore"
            )

            df = df.merge(
                other,
                on="country_code",
                how="left"
            )

    # Remove countries without GDP
    df = df.dropna(subset=["gdp_usd"])

    # Select 100 largest economies
    df = (
        df.sort_values(
            "gdp_usd",
            ascending=False
        )
        .head(COUNTRY_LIMIT)
        .copy()
    )

    # ======================================
    # 4. CLEAN DATAFRAME
    # ======================================

    df = df.rename(columns={
        "gdp_usd_year": "gdp_year",
        "export_sales_usd_year": "export_year",
        "import_sales_usd_year": "import_year"
    })

    columns = [
        "country_code",
        "country",
        "gdp_usd",
        "gdp_year",
        "export_sales_usd",
        "export_year",
        "import_sales_usd",
        "import_year"
    ]

    df = df[columns]

    # Sort alphabetically by country
    df = df.sort_values(
        "country"
    ).reset_index(drop=True)

    # ======================================
    # 5. EXPORT FILES
    # ======================================

    csv_file = "world_economy_100.csv"
    json_file = "world_economy_100.json"

    df.to_csv(
        csv_file,
        index=False,
        na_rep=""
    )

    df.to_json(
        json_file,
        orient="records",
        indent=4
    )

    # ======================================
    # 6. DISPLAY RESULTS
    # ======================================

    print("\n================================")
    print("DATASET GENERATION SUCCESSFUL")
    print("================================")

    print(f"\nCountries collected: {len(df)}")

    print(f"CSV file: {csv_file}")
    print(f"JSON file: {json_file}")

    print("\nFirst five records:")
    print(df.head().to_string(index=False))

    print("\nDataset information:")
    print(df.info())

    print("\nMissing values:")
    print(df.isnull().sum())

    return df


# ==========================================
# 7. EXECUTION
# ==========================================

if __name__ == "__main__":

    try:

        dataset = build_dataset()

    except requests.exceptions.RequestException as error:

        print("\nNETWORK ERROR:", error, flush=True)

    except Exception as error:

        print("\nPROGRAM ERROR:", error, flush=True)
        raise

    finally:

        session.close()
