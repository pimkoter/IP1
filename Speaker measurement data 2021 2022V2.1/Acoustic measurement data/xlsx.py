import pandas as pd


def resample(data: pd.DataFrame) -> pd.DataFrame:
    f: float = data.index

    # Met deze grenzen / modulo kan je compressie aanpassen
    mask: bool = (
        ((f >= 0) & (f < 100) & (f % 1 == 0))
        | ((f >= 100) & (f < 1000) & (f % 5 == 0))
        | ((f >= 1000) & (f < 5000) & (f % 10 == 0))
        | ((f >= 5000) & (f <= 20000) & (f % 20 == 0))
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

master: pd.DataFrame = pd.DataFrame(
    {
        "Frequency (Hz)": data[0]["Frequency (Hz)"],
        "Bass (dB)": data[0]["Power Response [dB]"],
        "Mid (dB)": data[1]["Power Response [dB]"],
        "Tweeter (dB)": data[2]["Power Response [dB]"],
    }
)

# Resample de master frame
master = resample(master)

# Export to Excel
master.to_excel("test.xlsx", index=False, header=False)
