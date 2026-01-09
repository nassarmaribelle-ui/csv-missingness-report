from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "sample" / "clinical_data.csv"
OUT_EXAMPLE = ROOT / "outputs" / "example"


def load_data(path):
    return pd.read_csv(path)


def missingness_table(df):
    miss = df.isna().sum().to_frame("missing_n")
    miss["missing_pct"] = (miss["missing_n"] / len(df)) * 100
    return miss


def plot_missingness(miss_df):
    plt.figure(figsize=(6, 4))
    miss_df["missing_pct"].plot(kind="bar")
    plt.ylabel("Missing (%)")
    plt.title("Missing data per variable")
    plt.tight_layout()
    plt.savefig(OUT_EXAMPLE / "missingness_barplot.png", dpi=200)
    plt.close()


def main():
    OUT_EXAMPLE.mkdir(parents=True, exist_ok=True)

    df = load_data(DATA_PATH)
    miss = missingness_table(df)
    miss.to_csv(OUT_EXAMPLE / "missingness_summary.csv")

    plot_missingness(miss)
    print("Missingness report generated.")


if __name__ == "__main__":
    main()
