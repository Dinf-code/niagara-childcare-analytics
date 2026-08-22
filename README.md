# Niagara Region Early Years & Child Care Systems Analytics

An independent portfolio project that converts Ontario's licensed child-care registry into a decision-support dataset and Power BI dashboard for Niagara Region system planning.

The project demonstrates a reproducible workflow for data cleaning, licence-level deduplication, operational-status classification, CWELCC growth-priority enrichment, and municipal service-access analysis.

> **Important:** This is an independent analytical portfolio project. It was not produced by, commissioned by, or endorsed by Niagara Region or the Government of Ontario.

## Project objectives

- Prepare the July 2026 Ontario licensed child-care registry for Niagara-focused analysis.
- Reduce repeated registry records to one record per licence number.
- Distinguish active and inactive licensed programs using explicit status logic.
- Map licensed programs to Niagara's CWELCC priority-growth municipalities.
- Examine municipal operational vulnerability, language-service availability, and scheduling flexibility.
- Produce a Power BI-ready dataset for an executive planning dashboard.

## Repository structure

```text
niagara-childcare-analytics/
├── README.md
├── clean_data.py
├── add_targets.py
├── clean_niagara_childcare_data.csv
└── niagara_childcare_with_targets.csv
```

| File | Purpose |
|---|---|
| `clean_data.py` | Loads the provincial Excel registry, standardizes its schema, filters Niagara records, cleans status and program fields, and deduplicates the data at licence level. |
| `add_targets.py` | Enriches the cleaned registry with priority-growth, neighbourhood, language-access, operational-status, and scheduling-analysis fields. |
| `clean_niagara_childcare_data.csv` | Intermediate output produced by `clean_data.py`. |
| `niagara_childcare_with_targets.csv` | Final 26-column dataset used as the Power BI source. |

## Pipeline

```text
Ontario licensed child-care registry (.xlsx)
                    |
                    v
             clean_data.py
                    |
                    v
    clean_niagara_childcare_data.csv
                    |
                    v
             add_targets.py
                    |
                    v
    niagara_childcare_with_targets.csv
                    |
                    v
             Power BI dashboard
```

## Technology

- Python 3
- pandas
- NumPy
- openpyxl
- Power BI Desktop
- Git and GitHub

## Run the project

### 1. Install dependencies

```bash
python3 -m pip install pandas numpy openpyxl
```

### 2. Add the source workbook

Place the downloaded Ontario registry workbook in the same project folder as the scripts. Confirm that the input filename configured in `clean_data.py` matches the workbook's actual filename.

### 3. Run the cleaning stage

```bash
python3 clean_data.py
```

Expected output:

```text
clean_niagara_childcare_data.csv
```

### 4. Run the enrichment stage

```bash
python3 add_targets.py
```

Expected output:

```text
niagara_childcare_with_targets.csv
```

## Final dataset snapshot

The July 2026 processed dataset contains:

| Metric | Result |
|---|---:|
| Distinct licence records | 296 |
| Active licensed programs | 212 |
| Inactive licence records | 84 |
| Priority-growth municipality flag: Yes | 243 |
| Priority-growth municipality flag: No | 53 |
| Final columns | 26 |

The raw Niagara extract contained repeated records. The pipeline resolves these structural duplicates using `licence_number`, producing one analytical record per distinct licence.

## Power BI dashboard

The final dashboard addresses five system-planning questions:

1. **Expansion target alignment** — How is Niagara's target of 4,296 new licensed spaces distributed across 2022–2026?
2. **Geographic alignment** — What share of active licensed programs operates within municipalities containing identified priority-growth communities?
3. **Operational vulnerability** — Which municipalities have the greatest concentration of inactive or recently inactive licence records?
4. **Language-service availability** — Where are French-language and other multilingual services listed in the active registry?
5. **Scheduling flexibility** — How common are full-day, half-day, before/after-school, extended-hours, and overnight/weekend options?

## Selected findings

- **212 of 296** distinct licence records were classified as active in the July 2026 snapshot.
- **182 of 212 active licences (85.8%)** were located in municipalities associated with the priority-growth framework; 30 were in other Niagara municipalities.
- The inactive group comprised **24 recently inactive records** with closure or termination dates from 2022–2026 and **60 historical or undated inactive records**.
- Among active licences, the registry listed **194 English-only**, **17 French-available**, and **1 other multilingual** program.
- Listed scheduling options included **132 before/after-school**, **130 full-day**, **58 half-day**, **1 flexible/extended-hours**, and **1 overnight/weekend** licence. These categories can overlap because one licence may offer multiple options.

## Interpretation cautions

- A licence count is **not** a count of licensed child-care spaces.
- The 4,296 figure is Niagara's **2022–2026 expansion target**, not the number of facilities expected.
- Allocation, licensing, staffing, opening, enrolment, and operational delivery are different milestones.
- The priority flag identifies a licence's **municipality-level alignment**. It does not prove that the facility lies inside an official priority-neighbourhood boundary.
- Listed language or scheduling availability does not establish adequacy without capacity, enrolment, population, demand, and wait-list data.
- The registry does not contain ECE vacancy, wage, turnover, agency-staffing, or staffing-related room-closure data. Staffing causation therefore cannot be inferred from this dataset alone.

## Recommended next data integrations

- Licensed capacity and operational spaces by age group
- CWELCC allocation and opening milestones by project
- Enrolment, vacancies, wait lists, and population growth
- Geocoded priority-neighbourhood boundaries
- RECE vacancies, wages, turnover, and recruitment timelines
- Rooms or spaces unavailable because of staffing constraints

## Data sources

- [Ontario Licensed Child Care Facilities dataset](https://data.ontario.ca/en/dataset/licensed-child-care-facilities-in-ontario)
- [Government of Canada Open Data record](https://open.canada.ca/data/en/dataset/7efd8b4b-cc63-4337-a551-c940a346605b)
- [Niagara Region CWELCC Directed Growth Plan](https://www.niagararegion.ca/living/childcare/early-learning-child-care-system/expansion-plan.aspx)

## Author

**Dinachi Onuchukwu, MSc**  
Data analytics, systems planning, and decision-support portfolio project  
August 2026

## Licence

This repository is intended for portfolio, educational, and analytical demonstration purposes. Source data remains subject to the terms of the applicable government open-data licence.
