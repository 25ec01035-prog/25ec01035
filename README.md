# 25EC01035

## E1: Setup

Installed versions:

- Python 3.14.7
- NumPy 2.5.1
- Pandas 3.0.5
- Matplotlib 3.11.1

## E2: Git Log

```text
* 51e2b8a (HEAD -> master) third commit
* 1b94457 second commit
* 5b41f3c first commit
```

## Exercises and Data Files

| Exercise | Script | Data File(s) Used | Description |
|-----------|----------|-----------|-----------|
| E6 | q6_read_data.py | id-vds.csv | Read MOSFET Id-Vds data and display dataframe information |
| E7 | q7_plot_data.py | id-vds.csv | Plot MOSFET output characteristics (Id-Vds curves) |
| E8 | q8_plot_data.py | id-vds.csv | Calculate and plot output conductance (gd) |
| E9 | q9_plot_data.py | id_vgs.csv | Plot Id and transconductance (gm) |
| E10 | q10_plot_data.py | id_vgs.csv | Threshold voltage extraction using linear extrapolation |
| E11 | q11_plot_data.py | Diode_IV_Temperature.csv | Plot diode I-V characteristics at different temperatures |
| E12A | q12a_plot_data.py | idvds_qs_vg=3.csv, idvds_tox_vg=3.csv | MOSFET Id-Vds characteristics using SPICE Level 1 |
| E12B | q12b_plot_data.py | idvgs_qs_vd=1.csv, idvgs_tox_vd=1.csv | MOSFET characteristics using SPICE Level 3 |

## How to Run

```bash
python q6_read_data.py
python q7_plot_data.py
python q8_plot_data.py
python q9_plot_data.py
python q10_plot_data.py
python q11_plot_data.py
python q12a_plot_data.py
python q12b_plot_data.py
```

## Repository Data Files

- id-vds.csv
- id_vgs.csv
- diodeiv_temperature.csv
- idvds_qs_vg=3.csv
- idvds_tox_vg=3.csv
- idvgs_qs_vd=1.csv
- idvgs_tox_vd=1.csv

## Generated Output Files

- E7_output_characteristics.png
- E8_output_conductance.png
- E9_transconductance.png
- E10_threshold.png
- E11_diode_characteristics.png
- E12_SPICE_Level1.png
- E12B.png

