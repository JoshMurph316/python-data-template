import pandas as pd
import sys
from pathlib import Path

def load_data(file_path: Path) -> pd.DataFrame:
    """Load CSV data into a DataFrame."""
    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        print(f"Error loading file: {e}")
        sys.exit(1)

def summarize(df: pd.DataFrame):
    """Print basic summary of the dataset."""
    print("\n=== DATA PREVIEW ===")
    print(df.head())

    print("\n=== COLUMNS ===")
    print(df.columns.tolist())

    print("\n=== BASIC INFO ===")
    df.info()

def main():
    if len(sys.argv) < 2:
        print("Usage: python analyze.py <path_to_csv>")
        sys.exit(1)

    file_path = Path(sys.argv[1])

    if not file_path.exists():
        print(f"File not found: {file_path}")
        sys.exit(1)

    df = load_data(file_path)
    summarize(df)

if __name__ == "__main__":
    main()