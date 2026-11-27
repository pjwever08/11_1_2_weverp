"""
Course Number: ENGR 13100

Description:
    This program reads a CSV file containing mass and volume data for various metal samples, calculates their densities, and compares the performance of different methods (for loop, NumPy, and pandas) for these calculations. It also handles missing data and sorts the results.

Assignment Information:
    Assignment:     11.1.2
    Author:         Paul (PJ) Wever, weverp@purdue.edu
    Section:        215
    Team:           06

"""

import csv
import time
import numpy as np
import pandas as pd

def main():
    CSV_PATH = "metal_mass_volume.csv"
### Part Zero ###
    with open(CSV_PATH, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

        start = time.perf_counter()
        print("Original Data - For Loop:")
        print()
        print(rows)
        print()
        for row in rows:
            density_loop = [float(row["Mass_g"]) / float(row["Volume_cm3"]) for row in rows]
        print("Density (Loop):")
        print()
        print([round(density, 1) for density in density_loop])
        print()
        end = time.perf_counter()
        loop_time = end - start
        print(f"Loop execution time (s): {loop_time:.6f}")
        print()
        print()

### Part One ###
    start = time.perf_counter()
    print("Original Data - NumPy:")
    print()
    numpy_df = pd.read_csv(CSV_PATH)
    print(numpy_df)
    print()
    mass_np = numpy_df["Mass_g"].to_numpy()
    volume_np = numpy_df["Volume_cm3"].to_numpy()
    density_np = mass_np / volume_np
    print("Density (numpy):")
    print()
    print(np.round(density_np, 1))
    print()
    end = time.perf_counter()
    numpy_time = end - start
    print(f"NumPy Time: {numpy_time:.6f}")
    print()
    print()

### Part Two ###
    start = time.perf_counter()
    print("Original Data - Pandas:")
    print()
    pandas_df = pd.read_csv(CSV_PATH)
    print(pandas_df)
    print()
    density_pd = pandas_df["Mass_g"] / pandas_df["Volume_cm3"]
    pandas_df["Density_g/cm3"] = density_pd
    print("Density (pandas):")
    print()
    print(np.round(pandas_df, 1))
    print()
    end = time.perf_counter()
    pandas_time = end - start
    print(f"pandas execution time (s): {pandas_time:.6f}")
    print()

### Part Three ###
    print("Equivalence Checks:")
    print()
    print("type(mass_np): " + str(type(mass_np)))
    print("mass.dtype: " + str(mass_np.dtype))
    print("type(pandas_df['Mass_g'].values): " + str(type(pandas_df["Mass_g"].values)))
    print()
    pandas_df["Mass_g"].to_numpy()

    np.array_equal(mass_np, pandas_df["Mass_g"].to_numpy())
    print("mass arrays equal (NumPy vs pandas): " + str(np.array_equal(mass_np, pandas_df["Mass_g"].to_numpy())))
    dtype_match = mass_np.dtype == pandas_df["Mass_g"].to_numpy().dtype
    print("dtype match (pandas vs NumPy): " + str(dtype_match))
    np.allclose(mass_np, pandas_df["Mass_g"].to_numpy())
    print("density values allclose (NumPy vs pandas): " + str(np.allclose(mass_np, pandas_df["Mass_g"].to_numpy())))
    print()

### Part Four ###
    pandas_df.sort_values(
        by="Density_g/cm3",
        ascending=True,
        inplace=True
    )
    print("Sorted by Density (pandas):")
    print()
    print(np.round(pandas_df, 1))
    print()

    density_np.sort()
    density_np[:] = density_np[::1]
    print("Sorted Density (NumPy array):")
    print()
    print(np.round(density_np, 1))
    print()

    mass_np = numpy_df["Mass_g"].to_numpy(dtype=float, copy=True)
    mass_np[0] = np.nan
    pandas_df.loc[pandas_df.index[0], "Mass_g"] = np.nan

    density_np = mass_np / volume_np
    print("Density with Missing Mass (NumPy):")
    print()
    print(np.round(density_np, 1))
    print()

    pandas_df.sort_values(
        by="Sample",
        ascending=True,
        inplace=True
    )
    density_pd = pandas_df["Mass_g"] / pandas_df["Volume_cm3"]
    pandas_df["Density_g/cm3"] = density_pd
    print("Density with Missing Mass (Pandas):")
    print()
    print(np.round(pandas_df, 1))
    print()

    if pandas_df["Density_g/cm3"].isna().any():
        print("NaN detected via pandas .isna(): true")

if __name__ == "__main__":
    main()
