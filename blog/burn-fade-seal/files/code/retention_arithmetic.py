"""Arithmetic behind "Burn, Fade, Seal: A Retention Schedule for the Internet".

Every input is a published figure; the source is named next to it.
Run with:  python3 retention_arithmetic.py
"""

import math

# --- Electricity of stored data -------------------------------------------
DC_TWH_2024 = 415          # IEA, Energy and AI: data-centre use in 2024, TWh
DC_SHARE_OF_WORLD = 0.015  # IEA: about 1.5% of world electricity
STORAGE_SHARE = 0.05       # IEA: storage systems ~5% of data-centre electricity
GRID_G_PER_KWH = 473       # Ember, Global Electricity Review 2025: 2024 world average

storage_twh = DC_TWH_2024 * STORAGE_SHARE
avg_gw = storage_twh * 1e12 / 8760 / 1e9
world_share = DC_SHARE_OF_WORLD * STORAGE_SHARE
storage_mt_co2 = storage_twh * 1e9 * GRID_G_PER_KWH / 1e6 / 1e6  # kWh * g/kWh -> t -> Mt
print(f"Storage electricity: {storage_twh:.1f} TWh/yr, average {avg_gw:.2f} GW, "
      f"{world_share:.3%} of world electricity, about {storage_mt_co2:.1f} Mt CO2/yr")

# --- Power of one exabyte on 30 TB HAMR drives -------------------------------
W_PER_TB_30TB = 0.35       # Seagate Mozaic 3+ white paper: 30 TB Exos
print(f"1 EB at {W_PER_TB_30TB} W/TB: {1e6 * W_PER_TB_30TB / 1e3:.0f} kW at the drives")

# --- Manufacturing versus running ---------------------------------------------
MANUFACTURING_MT_2021 = 20   # Tannu and Nair (2022): storage-device manufacturing, 2021
print(f"Manufacturing / running: {MANUFACTURING_MT_2021 / storage_mt_co2:.1f}x "
      "(different years; Tannu and Nair's flash figures are the high end)")
print(f"Flash/disk embodied ratio: Tannu and Nair {160 / 20:.0f}x, "
      f"Pure Storage {2.5 / 1.3:.1f}x")

# --- Price of the flash escape hatch ------------------------------------------
QLC_30TB_USD, HDD_30TB_USD = 18080, 1216   # VDURA index, August 2026
print(f"30 TB QLC SSD / 30 TB disk: {QLC_30TB_USD / HDD_30TB_USD:.1f}x")

# --- Landauer limit -------------------------------------------------------------
K_B = 1.380649e-23         # J/K
T = 300                    # K, room temperature
SUGAR_J_PER_G = 16.7e3     # about 4 kcal per gram
e_bit = K_B * T * math.log(2)
e_zb = e_bit * 8e21        # one zettabyte = 8e21 bits
print(f"Landauer: {e_bit:.2e} J/bit; erasing 1 ZB costs at least {e_zb:.0f} J, "
      f"the energy in {e_zb / SUGAR_J_PER_G * 1e3:.1f} mg of sugar")

# --- Usenet on tape ---------------------------------------------------------------
TAPES, MB_PER_TAPE = 141, 120   # Henry Spencer's UTZOO tapes (Salon, 2002)
print(f"UTZOO tapes: about {TAPES * MB_PER_TAPE / 1000:.0f} GB")

# --- CERN trigger -------------------------------------------------------------------
print(f"ATLAS keeps 1 collision in {40e6 / 1000:,.0f}")

# --- Tape and archival media ---------------------------------------------------------
LTO_2025_EB_COMPRESSED, LTO_RATIO = 160.3, 2.5   # LTO Program
print(f"LTO 2025 native capacity: {LTO_2025_EB_COMPRESSED / LTO_RATIO:.0f} EB")
print(f"Tape / disk media revenue, 2021 (Rosenthal): {0.51 / 28.0:.1%}")
