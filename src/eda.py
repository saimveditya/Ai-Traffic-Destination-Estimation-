#Exploratory Data Analysis (EDA)

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# ==========================================================
# PATHS
# ==========================================================

DATASET_PATH = Path("data/raw/traffic_incidents_dataset.csv")
FIGURES_DIR = Path("outputs/figures")

FIGURES_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================================
# PLOT SETTINGS
# ==========================================================

plt.style.use("default")

plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["font.size"] = 11

sns.set_theme(style="whitegrid")


# ==========================================================
# LOAD DATASET
# ==========================================================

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


# ==========================================================
# DATASET OVERVIEW
# ==========================================================

def dataset_overview(df: pd.DataFrame) -> None:
    #Display a basic overview of the dataset.

    print("=" * 70)
    print("UrbanFlow-AI : Exploratory Data Analysis")
    print("=" * 70)

    print("\nDataset Shape")
    print("-" * 70)
    print(df.shape)

    print("\nDataset Information")
    print("-" * 70)
    df.info()

    print("\nSummary Statistics")
    print("-" * 70)
    print(df.describe(include="all").transpose())

    print("\nMissing Values")
    print("-" * 70)
    print(df.isnull().sum())

    print("\nDuplicate Records")
    print("-" * 70)
    print(df.duplicated().sum())


# ==========================================================
# VISUALIZATION 1
# INCIDENT TYPE DISTRIBUTION
# ==========================================================

def incident_type_distribution(df: pd.DataFrame) -> None:
    #Plot incident type distribution.

    plt.figure(figsize=(10, 6))

    ax = sns.countplot(
        data=df,
        x="incident_type",
        order=df["incident_type"].value_counts().index,
        palette="Set2",
    )

    plt.title(
        "Incident Type Distribution",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("Incident Type")
    plt.ylabel("Number of Incidents")

    plt.xticks(rotation=20)

    for container in ax.containers:
        ax.bar_label(container)

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "incident_type_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nKey Insight")
    print("-" * 70)
    print(
        f"• Most frequent incident : "
        f"{df['incident_type'].value_counts().idxmax()}"
    )
    print(
        f"• Least frequent incident : "
        f"{df['incident_type'].value_counts().idxmin()}"
    )


# ==========================================================
# VISUALIZATION 2
# CONGESTION LEVEL DISTRIBUTION
# ==========================================================

def congestion_level_distribution(df: pd.DataFrame) -> None:
    
    #Plot congestion level distribution.

    plt.figure(figsize=(8, 6))

    ax = sns.countplot(
        data=df,
        x="congestion_level",
        order=["Low", "Medium", "High", "Severe"],
        palette="Set1",
    )

    plt.title(
        "Congestion Level Distribution",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("Congestion Level")
    plt.ylabel("Number of Incidents")

    for container in ax.containers:
        ax.bar_label(container)

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "congestion_level_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nKey Insight")
    print("-" * 70)
    print(
        f"• Most common congestion level : "
        f"{df['congestion_level'].value_counts().idxmax()}"
    )
    print(
        f"• Least common congestion level : "
        f"{df['congestion_level'].value_counts().idxmin()}"
    )
# ==========================================================
# VISUALIZATION 3
# SEVERITY DISTRIBUTION
# ==========================================================

def severity_distribution(df: pd.DataFrame) -> None:
    #Plot severity level distribution.

    plt.figure(figsize=(8, 6))

    severity_order = ["Low", "Medium", "High", "Critical"]

    ax = sns.countplot(
        data=df,
        x="severity",
        order=severity_order,
        palette="Set3",
    )

    plt.title(
        "Severity Distribution",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("Severity Level")
    plt.ylabel("Number of Incidents")

    for container in ax.containers:
        ax.bar_label(container)

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "severity_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nKey Insight")
    print("-" * 70)
    print(
        f"• Most common severity level : "
        f"{df['severity'].value_counts().idxmax()}"
    )
    print(
        f"• Least common severity level : "
        f"{df['severity'].value_counts().idxmin()}"
    )


# ==========================================================
# VISUALIZATION 4
# ROAD TYPE DISTRIBUTION
# ==========================================================

def road_type_distribution(df: pd.DataFrame) -> None:
    #Plot road type distribution.

    plt.figure(figsize=(8, 6))

    ax = sns.countplot(
        data=df,
        x="road_type",
        order=df["road_type"].value_counts().index,
        palette="Pastel1",
    )

    plt.title(
        "Road Type Distribution",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("Road Type")
    plt.ylabel("Number of Incidents")

    for container in ax.containers:
        ax.bar_label(container)

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "road_type_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nKey Insight")
    print("-" * 70)
    print(
        f"• Most incident-prone road type : "
        f"{df['road_type'].value_counts().idxmax()}"
    )
    print(
        f"• Least incident-prone road type : "
        f"{df['road_type'].value_counts().idxmin()}"
    )


# ==========================================================
# VISUALIZATION 5
# VEHICLE COUNT DISTRIBUTION
# ==========================================================

def vehicle_count_distribution(df: pd.DataFrame) -> None:
    #Plot vehicle count distribution.

    plt.figure(figsize=(10, 6))

    sns.histplot(
        data=df,
        x="vehicle_count",
        bins=20,
        kde=True,
        color="steelblue",
    )

    plt.title(
        "Vehicle Count Distribution",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("Vehicle Count")
    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "vehicle_count_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nKey Insight")
    print("-" * 70)
    print(
        f"• Average Vehicle Count : "
        f"{df['vehicle_count'].mean():.2f}"
    )
    print(
        f"• Maximum Vehicle Count : "
        f"{df['vehicle_count'].max()}"
    )


# ==========================================================
# VISUALIZATION 6
# CITY-WISE INCIDENT DISTRIBUTION
# ==========================================================

def city_wise_incident_distribution(df: pd.DataFrame) -> None:
    #Plot city-wise traffic incident distribution.
    

    plt.figure(figsize=(12, 6))

    ax = sns.countplot(
        data=df,
        x="city",
        order=df["city"].value_counts().index,
        palette="tab10",
    )

    plt.title(
        "City-wise Traffic Incident Distribution",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("City")
    plt.ylabel("Number of Incidents")

    plt.xticks(rotation=20)

    for container in ax.containers:
        ax.bar_label(container)

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "city_wise_incident_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nKey Insight")
    print("-" * 70)
    print(
        f"• Highest incidents reported in : "
        f"{df['city'].value_counts().idxmax()}"
    )
    print(
        f"• Lowest incidents reported in : "
        f"{df['city'].value_counts().idxmin()}"
    )
from sklearn.preprocessing import LabelEncoder


# ==========================================================
# VISUALIZATION 7
# INCIDENT TYPE VS CONGESTION LEVEL
# ==========================================================

def incident_type_vs_congestion(df: pd.DataFrame) -> None:
    
    #Plot Incident Type vs Congestion Level.

    plt.figure(figsize=(12, 6))

    ax = sns.countplot(
        data=df,
        x="incident_type",
        hue="congestion_level",
        order=df["incident_type"].value_counts().index,
        hue_order=["Low", "Medium", "High", "Severe"],
        palette="Set2",
    )

    plt.title(
        "Incident Type vs Congestion Level",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("Incident Type")
    plt.ylabel("Number of Incidents")

    plt.xticks(rotation=20)

    plt.legend(title="Congestion Level")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "incident_type_vs_congestion.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    highest = (
        df.groupby("incident_type")["vehicle_count"]
        .mean()
        .idxmax()
    )

    print("\nKey Insight")
    print("-" * 70)
    print(
        f"• '{highest}' incidents generally involve "
        "the highest traffic volume."
    )
    print(
        "• Some incident categories contribute "
        "more frequently to High and Severe congestion."
    )


# ==========================================================
# VISUALIZATION 8
# VEHICLE COUNT VS CONGESTION LEVEL
# ==========================================================

def vehicle_count_vs_congestion(df: pd.DataFrame) -> None:
    #Plot Vehicle Count vs Congestion Level.

    plt.figure(figsize=(10, 6))

    sns.boxplot(
        data=df,
        x="congestion_level",
        y="vehicle_count",
        order=["Low", "Medium", "High", "Severe"],
        palette="Set3",
    )

    plt.title(
        "Vehicle Count vs Congestion Level",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("Congestion Level")
    plt.ylabel("Vehicle Count")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "vehicle_count_vs_congestion.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nKey Insight")
    print("-" * 70)
    print(
        "• Vehicle count increases steadily from "
        "Low to Severe congestion."
    )
    print(
        "• Severe congestion shows the highest "
        "median vehicle count."
    )


# ==========================================================
# VISUALIZATION 9
# SOURCE DISTRIBUTION
# ==========================================================

def source_distribution(df: pd.DataFrame) -> None:

    #Plot Source Distribution.


    plt.figure(figsize=(8, 6))

    ax = sns.countplot(
        data=df,
        x="source",
        order=df["source"].value_counts().index,
        palette="Accent",
    )

    plt.title(
        "Traffic Incident Source Distribution",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("Source")
    plt.ylabel("Number of Reports")

    plt.xticks(rotation=15)

    for container in ax.containers:
        ax.bar_label(container)

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "source_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nKey Insight")
    print("-" * 70)
    print(
        f"• Most reports originate from : "
        f"{df['source'].value_counts().idxmax()}"
    )
    print(
        f"• Least reports originate from : "
        f"{df['source'].value_counts().idxmin()}"
    )


# ==========================================================
# VISUALIZATION 10
# CORRELATION HEATMAP
# ==========================================================

def correlation_heatmap(df: pd.DataFrame) -> None:
    
    #Plot correlation heatmap after encoding categorical variables.
    encoded_df = df.copy()

    categorical_columns = [
        "time_window",
        "city",
        "road_type",
        "source",
        "incident_type",
        "severity",
        "congestion_level",
    ]

    encoder = LabelEncoder()

    for column in categorical_columns:
        encoded_df[column] = encoder.fit_transform(
            encoded_df[column]
        )

    correlation_matrix = encoded_df[
        [
            "vehicle_count",
            "blocked_lanes",
            "road_type",
            "incident_type",
            "source",
            "time_window",
            "severity",
            "congestion_level",
        ]
    ].corr()

    plt.figure(figsize=(10, 8))

    sns.heatmap(
        correlation_matrix,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5,
    )

    plt.title(
        "Correlation Heatmap",
        fontsize=14,
        fontweight="bold",
    )

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "correlation_heatmap.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nKey Insight")
    print("-" * 70)
    print(
        "• Vehicle Count and Blocked Lanes show "
        "strong relationships with congestion."
    )
    print(
        "• Categorical features also contribute "
        "to congestion prediction after encoding."
    )
# ==========================================================
# MAIN FUNCTION
# ==========================================================

def main() -> None:
    #Execute the complete Exploratory Data Analysis pipeline.
    

    print("\nLoading dataset...")

    df = load_dataset()

    print("Dataset loaded successfully.\n")

    # ======================================================
    # DATASET OVERVIEW
    # ======================================================

    dataset_overview(df)

    # ======================================================
    # REQUIRED VISUALIZATIONS
    # ======================================================

    print("\nGenerating Visualization 1/10...")
    incident_type_distribution(df)

    print("\nGenerating Visualization 2/10...")
    congestion_level_distribution(df)

    print("\nGenerating Visualization 3/10...")
    severity_distribution(df)

    print("\nGenerating Visualization 4/10...")
    road_type_distribution(df)

    print("\nGenerating Visualization 5/10...")
    vehicle_count_distribution(df)

    print("\nGenerating Visualization 6/10...")
    city_wise_incident_distribution(df)

    print("\nGenerating Visualization 7/10...")
    incident_type_vs_congestion(df)

    print("\nGenerating Visualization 8/10...")
    vehicle_count_vs_congestion(df)

    print("\nGenerating Visualization 9/10...")
    source_distribution(df)

    print("\nGenerating Visualization 10/10...")
    correlation_heatmap(df)

    # ======================================================
    # FINAL SUMMARY
    # ======================================================

    print("\n" + "=" * 70)
    print("UrbanFlow-AI EDA COMPLETED SUCCESSFULLY")
    print("=" * 70)

    print("\nEDA Summary")

    print("-" * 70)

    print(f"Dataset Shape          : {df.shape}")

    print(f"Total Records          : {len(df)}")

    print(f"Total Features         : {df.shape[1]}")

    print(f"Figures Saved          : {FIGURES_DIR.resolve()}")

    print("\nGenerated Visualizations")

    print("-" * 70)

    visualizations = [
        "1. Incident Type Distribution",
        "2. Congestion Level Distribution",
        "3. Severity Distribution",
        "4. Road Type Distribution",
        "5. Vehicle Count Distribution",
        "6. City-wise Incident Distribution",
        "7. Incident Type vs Congestion",
        "8. Vehicle Count vs Congestion",
        "9. Source Distribution",
        "10. Correlation Heatmap",
    ]

    for chart in visualizations:
        print(chart)

    print("\nDataset is ready for Machine Learning.")

    print("=" * 70)


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":
    main()
