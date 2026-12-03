import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.optimize as spo

FILES: list[str] = [
    "Bass_acoustic amplitude response.xlsx",
    "Mid_acoustic amplitude response.xlsx",
    "High_acoustic amplitude response.xlsx",
]

COMPONENTS: list[list[float]] = [
    [
        100,
        220,
        330,
        470,
        680,
        1000,
        1500,
        2200,
        2700,
        3300,
        3900,
        4700,
        5600,
        6800,
        8200,
        15000,
        22000,
        33000,
        47000,
        100000,
        150000,
        220000,
        330000,
    ],
    [0.15, 0.22, 0.33, 0.47, 0.68, 1, 1.5, 2.2, 3.3, 4.7, 6.8],
    [1, 1.5, 1.8, 2.2, 2.7, 3.3, 4.7, 5.6, 6.8, 8.2, 10, 12, 15, 18, 22],
]

# ==
# Functions
# ==

# Determine allowed cutoff-frequency values


def cutoff(cap_list, ind_list) -> list[float]:
    cof: list[float] = []
    for c in cap_list:
        for l in ind_list:
            f: float = 1 / (2 * math.pi * math.sqrt((c * 1e-9) * (l * 1e-3)))
            cof.append(round(f, 2))

    return sorted(cof)


cof = cutoff(COMPONENTS[0], COMPONENTS[1])


# Determine allowed attenuation values


def attenuation(resistance: list, load: float) -> list[float]:
    attenuation_values: list[float] = []

    for r1 in resistance:
        for r2 in resistance:
            attenuation_values.append((load * r2) / (load * r1 + r1 * r2 + load * r2))

    return sorted(attenuation_values)


attenuations = attenuation(COMPONENTS[2], 4)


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


# ==
# Black box optimization of cutoff frequencies
# ==


def totalDeviation(ab, cb, am, cml, cmh, ah, ch) -> float:

    run: pd.DataFrame = pd.DataFrame(
        {
            "Total": total(
                bassResponse(ab, cb),
                midRangeResponse(am, cml, cmh),
                tweeterResponse(ah, ch),
            )
        }
    )

    return np.abs(run["Total"].std())


optimal: list[float] = [3, 0, 0, 0, 0, 0, 1, 1]

for cb in cof:
    print((cof.index(cb) / len(cof)) * 100, "% cb")
    for cml in cof:
        print((cof.index(cml) / len(cof)) * 100, "% cml")
        for cmh in cof:
            print((cof.index(cmh) / len(cof)) * 100, "% cmh")
            for ch in cof:
                for ab in attenuations:
                    for am in attenuations:
                        for ah in attenuations:

                            dev: float = totalDeviation(ab, cb, am, cml, cmh, ah, ch)
                            if dev < optimal[0]:
                                optimal = [
                                    dev,
                                    ab,
                                    cb,
                                    am,
                                    cml,
                                    cmh,
                                    ah,
                                    ch,
                                ]


ab: float = optimal[1]
cb: float = optimal[2]
am: float = optimal[3]
cml: float = optimal[4]
cmh: float = optimal[5]
ah: float = optimal[6]
ch: float = optimal[7]


# ==
# Total result frame
# ==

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

plt.axvline(x=cb, color="black", lw=1, ls="--")
plt.axvline(x=cml, color="black", lw=1, ls="--")
plt.axvline(x=cmh, color="black", lw=1, ls="--")
plt.axvline(x=ch, color="black", lw=1, ls="--")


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

result.to_excel("test.xlsx")
