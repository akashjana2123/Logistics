# ULIP Data Collection Pipeline

Collects data from all ULIP staging APIs granted to `wzrd_ankita_usr` and
saves responses as JSON files, segregated by API family folder.

---

## Project Structure

```
ulip_scraper/
├── .env                        ← Credentials and settings (never commit this)
├── .gitignore
├── requirements.txt
├── main.py                     ← Entry point
├── config/
│   ├── __init__.py
│   └── api_registry.py         ← All 120+ API IDs with folder mapping and payloads
├── src/
│   ├── __init__.py
│   ├── auth.py                 ← Login and token management
│   ├── fetcher.py              ← API call logic with retry
│   ├── storage.py              ← File saving and folder creation
│   └── logger_setup.py        ← Console + file logging
├── data/                       ← Auto-created. One subfolder per API family.
│   ├── ICEGATE/
│   ├── VAHAN/
│   ├── FOIS/
│   └── ...
└── logs/                       ← Auto-created. One log file per run.
```

---

## Setup

```bash
# 1. Clone / unzip the project
cd ulip_scraper

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your password to .env
#    Open .env and set ULIP_PASSWORD=your_actual_password
```

---

## Running

```bash
# Run all APIs
python main.py

# Run only specific APIs
python main.py --apis ICEGATE_01 VAHAN_01 FOIS_01

# Run all APIs in one folder/group
python main.py --folder ICEGATE
```

---

## Output

- Each API response is saved as:
  `data/<FOLDER>/<API_ID>_<YYYYMMDD_HHMMSS>.json`

- A full run summary (status of every API call) is saved as:
  `data/run_summary_<YYYYMMDD_HHMMSS>.json`

- Logs are saved as:
  `logs/ulip_run_<YYYYMMDD_HHMMSS>.log`

---

## Filling in Payloads

Open `config/api_registry.py`. Every `"payload": {}` is a placeholder.
Once you receive the API schema/data dictionary from ULIP support,
replace each `{}` with the correct fields. Example:

```python
{"api_id": "VAHAN_01", "folder": "VAHAN", "payload": {"regNo": "KA01AB1234"}},
{"api_id": "ICEGATE_01", "folder": "ICEGATE", "payload": {"billOfLading": "ABCD1234567"}},
```

---

## API Family Reference

| Folder      | Description                              |
|-------------|------------------------------------------|
| MPT         | Major Port Trust                         |
| LDB         | Logistics Data Bank                      |
| EWAYBILL    | GST E-Way Bill                           |
| GATISHAKTI  | PM GatiShakti Infrastructure             |
| VOCPT       | V.O. Chidambaranar Port Trust            |
| ICEGATE     | Customs / Import-Export                  |
| DGFT        | Directorate General of Foreign Trade     |
| TOLL        | Toll / Highway Data                      |
| TGVAHAN     | Telangana Vehicle Registration           |
| PCS_06      | Port Community System EDI Messages       |
| PCS         | Port Community System Generic            |
| FASTAG      | FASTag / RFID Toll                       |
| SARATHI     | Driving Licence                          |
| TGSARATHI   | Telangana Driving Licence                |
| ACMES       | Air Cargo Management                     |
| JNPT        | Jawaharlal Nehru Port Trust              |
| IOCL        | Indian Oil Corporation                   |
| BLACKSPOT   | Road Accident Black Spots                |
| HPCL        | Hindustan Petroleum Corporation          |
| EVYATRA     | EV Travel Data                           |
| NOENTRY     | No Entry Zone                            |
| NMPT        | New Mangalore Port Trust                 |
| COPT        | Cochin Port Trust                        |
| MOPNG       | Ministry of Petroleum & Natural Gas      |
| FCI         | Food Corporation of India                |
| BPCL        | Bharat Petroleum Corporation             |
| CFSICD      | CFS / ICD Container Freight Station      |
| MBPT        | Mumbai Port Trust                        |
| VAHAN       | Vehicle Registration (National)          |
| IWAI        | Inland Waterways Authority of India      |
| IPORTMAN    | Intelligent Port Management              |
| FOIS        | Freight Operations Info System (Railway) |
| CARBON      | Carbon / Emissions Data                  |
| ADANI       | Adani Ports                              |
| ACCS        | Air Cargo Community System               |
| AAICLAS     | AAI Cargo Logistics                      |
