import pandas as pd


def resample(data: pd.DataFrame) -> pd.DataFrame:
    f: float = data.index

    # Met deze grenzen / modulo kan je compressie aanpassen
    mask: bool = (
        ((f >= 0) & (f < 300) & (f % 1 == 0))
        | ((f >= 300) & (f < 3000) & (f % 5 == 0))
        | ((f >= 3000) & (f < 15000) & (f % 10 == 0))
        | ((f >= 15000) & (f % 20 == 0))
    )
    return data.loc[mask]


# Point wel naar de goeie path, aanname is in Speakerdata/Acoustic measurement
FILES: list[str] = [
    "Bass_acoustic amplitude response.xlsx",
    "Mid_acoustic amplitude response.xlsx",
    "High_acoustic amplitude response.xlsx",
]

# Import Excel files
data: list[pd.DataFrame] = [pd.read_excel(file, skiprows=0) for file in FILES]

master: pd.DataFrame = (
    data[0][["Frequency (Hz)", "Power Response [dB]"]]
    .merge(
        data[1][["Frequency (Hz)", "Power Response [dB]"]],
        on="Frequency (Hz)",
        how="inner",
    )
    .merge(
        data[2][["Frequency (Hz)", "Power Response [dB]"]],
        on="Frequency (Hz)",
        how="inner",
    )
)

# Resample de master frame
master = resample(master)

# Export to Excel
master.to_excel("test.xlsx", index=False, header=False)
