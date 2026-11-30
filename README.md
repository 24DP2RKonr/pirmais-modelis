# Pirmais modelis no nulles

Projekts sakārto UCI "Heart Disease" datus un apmāca lēmumu koku, kas mēģina noteikt, vai pacientam ir sirds slimība. Rezultāti aprakstīti failā `rezultati.md`.

## Kas vajadzīgs

Python 3.11 vai jaunāks un bibliotēkas `pandas` un `scikit-learn`
(pārbaudīts ar Python 3.11.9, pandas 3.1.1, scikit-learn 1.9.1).

## Kā palaist (Windows PowerShell, projekta mapē)

    python -m venv .venv
    .venv\Scripts\python -m pip install pandas scikit-learn
    .venv\Scripts\python 01_tirisana.py
    .venv\Scripts\python 02_modelis.py

Pirmais skripts no `dati/data.csv` izveido `tirs.csv`, otrais apmāca modeli un izvada rezultātus.
