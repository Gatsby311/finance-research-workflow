# Numbered analysis pipeline

Run scripts in order. Each script should have one responsibility and write inspectable outputs.

```text
00_setup.py          packages, paths, seed, environment report
01_fetch_data.py     source-registered data acquisition
02_clean_data.py     cleaning, joins, codebook, attrition
03_main_analysis.py  main specification and coefficient output
04_robustness.py     pre-registered or explicitly justified checks
05_figures.py        figures from saved result objects
06_tables.py         tables and manuscript-ready fragments
07_reproduce.py      clean rerun and consistency checks
```

Do not skip a script silently. If a step is not applicable, record why in the project decision log.
