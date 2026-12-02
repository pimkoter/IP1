import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.optimize as spo

FILES: list[str] = [
    "Bass_acoustic amplitude response.xlsx",
    "Mid_acoustic amplitude response.xlsx",
    "High_acoustic amplitude response.xlsx",
]

# ==
# DUMMY VALUES
# ==
ab: int = 1
am: int = 1
ah: int = 1

cb: float = 300
ch: float = 4000

cml: float = 350
cmh: float = 3500

# ==
# Functions
# ==

# Determine allowed cutoff-frequency values
col: list[float] = []


def cutOffLow() -> float:
    return 0


coh: list[float] = []


def cutOffHigh() -> float:
    return 0


# Lowpass / highpass function definition
def lowPass(frequency, cutOff):
    frequency = np.asarray(frequency, dtype=float)

    return np.where(frequency <= cutOff, 0, -40 * np.log10(frequency / cutOff))


def highPass(frequency, cutOff):
    frequency = np.asarray(frequency, dtype=float)

    return np.where(frequency >= cutOff, 0, 40 * np.log10(frequency / cutOff))


# Import function for parsing excel files
data: list[pd.DataFrame] = [pd.read_excel(file, index_col=0) for file in FILES]
master: pd.DataFrame = pd.merge(data[0], data[1], on="Frequency (Hz)").merge(
    data[2], on="Frequency (Hz)"
)

master: pd.DataFrame = master.rename(
    columns={
        "Power Response [dB]_x": "Bass",
        "Power Response [dB]_y": "Midrange",
        "Power Response [dB]": "Tweeter",
    }
)


# Frequency responses after filters and attenuation
def bassResponse(attenuation: float, cutOff: float):
    return master["Bass"] + 20 * np.log10(attenuation) + lowPass(master.index, cutOff)


def midRangeResponse(attenuation: float, cutOffLow: float, cutOffHigh: float):
    return (
        master["Midrange"]
        + 20 * np.log10(attenuation)
        + lowPass(master.index, cutOffLow)
        + highPass(master.index, cutOffHigh)
    )


def tweeterResponse(attenuation: float, cutOff: float):
    return (
        master["Tweeter"] + 20 * np.log10(attenuation) + highPass(master.index, cutOff)
    )


# Total frequency response
def total(
    bassResponse: pd.DataFrame,
    midRangeResponse: pd.DataFrame,
    tweeterResponse: pd.DataFrame,
) -> pd.DataFrame:
    return 20 * np.log10(
        10 ** (bassResponse / 20)
        + 10 ** (midRangeResponse / 20)
        + 10 ** (tweeterResponse / 20)
    )


# Total result frame
result: pd.DataFrame = pd.DataFrame(
    {
        "Frequency (Hz)": master.index,
        "Bass": bassResponse(ab, cb),
        "Midrange": midRangeResponse(am, cml, cmh),
        "Tweeter": tweeterResponse(ah, ch),
        "Total": total(
            bassResponse(ab, cb),
            midRangeResponse(am, cml, cmh),
            tweeterResponse(ah, ch),
        ),
    }
).set_index("Frequency (Hz)")

# ==
# Graphing
# ==
plt.figure(figsize=(12, 6))  # Determine the size of the graph

# Plot the speaker frequency response as a function of dB
plt.plot(master.index, master["Bass"], label="Bass", ls="--", color="red")
plt.plot(master.index, master["Midrange"], label="Midrange", ls="--", color="blue")
plt.plot(master.index, master["Tweeter"], label="Tweeter", ls="--", color="green")

# Plot the speaker dB as function of frequency
plt.plot(result.index, result["Bass"], label="Bass", color="red")
plt.plot(result.index, result["Midrange"], label="Midrange", color="blue")
plt.plot(result.index, result["Tweeter"], label="Tweeter", color="green")
plt.plot(result.index, result["Total"], label="Total", color="black", lw=3)

# Plot the cut off frequencies
plt.axvline(x=cb, color="black", lw=1, ls="--")
plt.axvline(x=cml, color="black", lw=1, ls="--")
plt.axvline(x=cmh, color="black", lw=1, ls="--")
plt.axvline(x=ch, color="black", lw=1, ls="--")

plt.xlabel("Frequency (Hz)")
plt.xscale("log")
plt.xlim(10, 20000)  # Limit frequency range from 10 to 20000
plt.ylabel("Amplitude (dB)")
plt.ylim(-40, 10)  # Limit dB range from -20 to 0
plt.title("Acoustic Frequency Response")

plt.legend()  # Display legend in the top right
plt.show()

# Export everything to an excel file
result.to_excel("test.xlsx")
