#!/usr/bin/env python3
from matplotlib.axes import Axes
import pandas as pd
import matplotlib.pyplot as plt

# ==
# Helper functions
# ==


def getFrame(FILES: list[str]) -> list[pd.DataFrame]:
    results: list[pd.DataFrame] = []

    for file in FILES:
        df = pd.read_csv(file, index_col=0)
        results.append(df)

    return results


def makeGraph(
    FRAME: list[pd.DataFrame], CONTEXT: list[tuple[str, float, float]]
) -> None:
    for i, Data in enumerate(FRAME):
        name, db_low, db_high = CONTEXT[i]
        fig, ax1 = plt.subplots(figsize=(12, 6))

        # Gain: left Y-axis
        ax1.plot(Data.index, Data["gain_db"], label="Gain (dB)", color="black")

        ax1.set_xlabel(xlabel="Frequency (Hz)")
        ax1.set_ylabel(ylabel="Gain (dB)", color="black")

        ax1.set_xscale(value="log")
        ax1.set_xlim(left=Data.index.min(), right=Data.index.max())
        ax1.set_ylim(bottom=db_low, top=db_high)
        ax1.tick_params(axis="y", labelcolor="black")

        # Phase: right Y-axis
        ax2: Axes = ax1.twinx()
        ax2.plot(Data.index, Data["phase_deg"], label="Phase (Degrees)", color="blue")
        ax2.set_ylabel(ylabel="Phase (Degrees)", color="blue")
        ax2.set_ylim(bottom=-180, top=180)
        ax2.tick_params(axis="y", labelcolor="blue")

        # Title and grid
        plt.title(label=name)
        ax1.grid(visible=True, which="both", alpha=0.3)

        # Combined legend
        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()

        ax1.legend(lines1 + lines2, labels1 + labels2, loc="best")

        fig.savefig(fname=f"plots/{name}.png", dpi=300, bbox_inches="tight")


FILES: list[str] = [
    "measurement_2026-12-17_10_47_50.csv",
    # "measurement_2026-12-17_11_56_59.csv",
    "measurement_2026-12-17_10_08_02.csv",
    "measurement_2026-12-17_11_33_43.csv",
    "measurement_2026-12-17_12_22_42.csv",
]

CONTEXT: list[tuple[str, float, float]] = [
    # ["NAME", LOWER_DB_BOUND, UPPER_DB_BOUND]
    ("Bandpass frequeny response", -45, 0),
    # ("Highpass frequency response", -75, 0),
    ("Lowpass frequency response", -65, 5),
    ("Power amplifier frequency response", 0, 30),
    ("Bandpass frequency response", -45, 0),
]

RESULTS: list[pd.DataFrame] = getFrame(FILES)

# for i, df in enumerate(RESULTS):
#     print(f"\nDataFrame {i}:")
#     print(df)

makeGraph(RESULTS, CONTEXT)
# plt.show()
