import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

FILES: list[str] = [
    "Bass_acoustic amplitude response.xlsx",
    "Mid_acoustic amplitude response.xlsx",
    "High_acoustic amplitude response.xlsx",
]

# Attenuation
attenuation_bass: float = 1
attenuation_mid: float = 0.7
attenuation_high: float = 0.20

# Cutoff
cutoff_low: float = 277
cutoff_high: float = 2500


# ==
# Functions
# ==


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


def tweeterResponse(attenuation: float, cutOff: float) -> pd.Series:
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


# ==
# Total result frame
# ==

result: pd.DataFrame = pd.DataFrame(
    {
        "Frequency (Hz)": master.index,
        "Bass": bassResponse(attenuation_bass, cutoff_low),
        "Midrange": midRangeResponse(attenuation_mid, cutoff_high, cutoff_low),
        "Tweeter": tweeterResponse(attenuation_high, cutoff_high),
        "Total": total(
            bassResponse(attenuation_bass, cutoff_low),
            midRangeResponse(attenuation_mid, cutoff_high, cutoff_low),
            tweeterResponse(attenuation_high, cutoff_high),
        ),
    }
).set_index("Frequency (Hz)")


# ==
# Graphing
# ==

plt.figure(figsize=(12, 6))

# Plot the speaker frequency response as a function of dB

plt.plot(master.index, master["Bass"], label="Bass", ls="--", color="red")

plt.plot(master.index, master["Midrange"], label="Midrange", ls="--", color="blue")

plt.plot(master.index, master["Tweeter"], label="Tweeter", ls="--", color="green")


# Plot the filtered speaker responses

plt.plot(result.index, result["Bass"], label="Bass", color="red")

plt.plot(result.index, result["Midrange"], label="Midrange", color="blue")

plt.plot(result.index, result["Tweeter"], label="Tweeter", color="green")

plt.plot(result.index, result["Total"], label="Total", color="black", lw=3)


# Plot the cut off frequencies

# CHANGED: only two lines now, since the filters share their cutoff frequencies.
plt.axvline(x=cutoff_low, color="black", lw=1, ls="--")
plt.axvline(x=cutoff_high, color="black", lw=1, ls="--")

plt.xlabel("Frequency (Hz)")
plt.xscale("log")
plt.xlim(10, 20000)

plt.ylabel("Amplitude (dB)")
plt.ylim(-40, 10)

plt.title("Acoustic Frequency Response")

plt.legend()
plt.show()


# ==
# Export everything to an excel file
# ==

result.to_excel("result.xlsx")
