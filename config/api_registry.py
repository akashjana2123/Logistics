# config/api_registry.py
# -----------------------------------------------------------------------
# Central registry of all ULIP APIs granted to wzrd_ankita_usr.
# Each entry contains:
#   - api_id     : The ULIP API identifier string
#   - folder     : The subfolder inside /data/ where responses are saved
#   - payload    : The POST request body (fill in correct fields from ULIP docs)
# -----------------------------------------------------------------------
# NOTE: Payloads marked with {} are placeholders.
# Once you get the API schema/data dictionary from ULIP support,
# replace {} with the correct fields for each API.
# -----------------------------------------------------------------------

API_REGISTRY = [

    # ---- MPT (Major Port Trust) ----------------------------------------
    {"api_id": "MPT_01", "folder": "MPT", "payload": {}},
    {"api_id": "MPT_02", "folder": "MPT", "payload": {}},
    {"api_id": "MPT_03", "folder": "MPT", "payload": {}},

    # ---- LDB (Logistics Data Bank) -------------------------------------
    {"api_id": "LDB_01", "folder": "LDB", "payload": {}},

    # ---- EWAYBILL (GST E-Way Bill) -------------------------------------
    {"api_id": "EWAYBILL_01", "folder": "EWAYBILL", "payload": {}},

    # ---- GATISHAKTI (PM GatiShakti) ------------------------------------
    {"api_id": "GATISHAKTI_01", "folder": "GATISHAKTI", "payload": {}},
    {"api_id": "GATISHAKTI_02", "folder": "GATISHAKTI", "payload": {}},
    {"api_id": "GATISHAKTI_03", "folder": "GATISHAKTI", "payload": {}},
    {"api_id": "GATISHAKTI_04", "folder": "GATISHAKTI", "payload": {}},
    {"api_id": "GATISHAKTI_05", "folder": "GATISHAKTI", "payload": {}},

    # ---- VOCPT (V.O. Chidambaranar Port Trust) -------------------------
    {"api_id": "VOCPT_01", "folder": "VOCPT", "payload": {}},
    {"api_id": "VOCPT_02", "folder": "VOCPT", "payload": {}},
    {"api_id": "VOCPT_03", "folder": "VOCPT", "payload": {}},

    # ---- ICEGATE (Customs / Import-Export) -----------------------------
    {"api_id": "ICEGATE_01", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_02", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_03", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_04", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_05", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_06", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_07", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_08", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_09", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_10", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_11", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_12", "folder": "ICEGATE", "payload": {}},
    {"api_id": "ICEGATE_13", "folder": "ICEGATE", "payload": {}},

    # ---- DGFT (Directorate General of Foreign Trade) -------------------
    {"api_id": "DGFT_01", "folder": "DGFT", "payload": {}},
    {"api_id": "DGFT_02", "folder": "DGFT", "payload": {}},

    # ---- TOLL (Toll Data) ----------------------------------------------
    {"api_id": "TOLL_01", "folder": "TOLL", "payload": {}},

    # ---- TGVAHAN (Telangana Vehicle) -----------------------------------
    {"api_id": "TGVAHAN_01", "folder": "TGVAHAN", "payload": {}},

    # ---- PCS_06 (Port Community System - EDI Messages) -----------------
    {"api_id": "PCS_06_AGDORD",  "folder": "PCS_06", "payload": {}},
    {"api_id": "PCS_06_ETAETD",  "folder": "PCS_06", "payload": {}},
    {"api_id": "PCS_06_COARRI",  "folder": "PCS_06", "payload": {}},
    {"api_id": "PCS_06_CHPOI13", "folder": "PCS_06", "payload": {}},
    {"api_id": "PCS_06_CALINV",  "folder": "PCS_06", "payload": {}},
    {"api_id": "PCS_06_VESPRO",  "folder": "PCS_06", "payload": {}},
    {"api_id": "PCS_06_GOCOFR",  "folder": "PCS_06", "payload": {}},
    {"api_id": "PCS_06_VESDEP",  "folder": "PCS_06", "payload": {}},
    {"api_id": "PCS_06_CODECO",  "folder": "PCS_06", "payload": {}},
    {"api_id": "PCS_06_EICREP",  "folder": "PCS_06", "payload": {}},
    {"api_id": "PCS_06_CHSAE02", "folder": "PCS_06", "payload": {}},

    # ---- FASTAG (FASTag / RFID Toll) -----------------------------------
    {"api_id": "FASTAG_01", "folder": "FASTAG", "payload": {}},
    {"api_id": "FASTAG_02", "folder": "FASTAG", "payload": {}},

    # ---- SARATHI (Driving Licence) -------------------------------------
    {"api_id": "SARATHI_01", "folder": "SARATHI", "payload": {}},

    # ---- TGSARATHI (Telangana Sarathi) ---------------------------------
    {"api_id": "TGSARATHI_01", "folder": "TGSARATHI", "payload": {}},

    # ---- ACMES (Air Cargo Management) ----------------------------------
    {"api_id": "ACMES_01", "folder": "ACMES", "payload": {}},
    {"api_id": "ACMES_02", "folder": "ACMES", "payload": {}},

    # ---- JNPT (Jawaharlal Nehru Port Trust) ----------------------------
    {"api_id": "JNPT_01", "folder": "JNPT", "payload": {}},
    {"api_id": "JNPT_02", "folder": "JNPT", "payload": {}},
    {"api_id": "JNPT_03", "folder": "JNPT", "payload": {}},

    # ---- IOCL (Indian Oil Corporation) ---------------------------------
    {"api_id": "IOCL_01", "folder": "IOCL", "payload": {}},
    {"api_id": "IOCL_02", "folder": "IOCL", "payload": {}},

    # ---- BLACKSPOT (Road Accident Black Spots) -------------------------
    {"api_id": "BLACKSPOT_01", "folder": "BLACKSPOT", "payload": {}},

    # ---- HPCL (Hindustan Petroleum Corporation) ------------------------
    {"api_id": "HPCL_01", "folder": "HPCL", "payload": {}},
    {"api_id": "HPCL_02", "folder": "HPCL", "payload": {}},

    # ---- EVYATRA (EV Travel Data) --------------------------------------
    {"api_id": "EVYATRA_01", "folder": "EVYATRA", "payload": {}},

    # ---- NOENTRY (No Entry Zone) ---------------------------------------
    {"api_id": "NOENTRY_01", "folder": "NOENTRY", "payload": {}},

    # ---- NMPT (New Mangalore Port Trust) -------------------------------
    {"api_id": "NMPT_01", "folder": "NMPT", "payload": {}},
    {"api_id": "NMPT_02", "folder": "NMPT", "payload": {}},
    {"api_id": "NMPT_03", "folder": "NMPT", "payload": {}},
    {"api_id": "NMPT_04", "folder": "NMPT", "payload": {}},
    {"api_id": "NMPT_05", "folder": "NMPT", "payload": {}},

    # ---- COPT (Cochin Port Trust) --------------------------------------
    {"api_id": "COPT_01", "folder": "COPT", "payload": {}},
    {"api_id": "COPT_02", "folder": "COPT", "payload": {}},
    {"api_id": "COPT_03", "folder": "COPT", "payload": {}},

    # ---- MOPNG (Ministry of Petroleum & Natural Gas) -------------------
    {"api_id": "MOPNG_01", "folder": "MOPNG", "payload": {}},

    # ---- FCI (Food Corporation of India) --------------------------------
    {"api_id": "FCI_01", "folder": "FCI", "payload": {}},

    # ---- PCS (Port Community System - Generic) -------------------------
    {"api_id": "PCS_01", "folder": "PCS", "payload": {}},
    {"api_id": "PCS_02", "folder": "PCS", "payload": {}},
    {"api_id": "PCS_03", "folder": "PCS", "payload": {}},
    {"api_id": "PCS_04", "folder": "PCS", "payload": {}},
    {"api_id": "PCS_05", "folder": "PCS", "payload": {}},

    # ---- BPCL (Bharat Petroleum Corporation) ---------------------------
    {"api_id": "BPCL_01", "folder": "BPCL", "payload": {}},
    {"api_id": "BPCL_02", "folder": "BPCL", "payload": {}},

    # ---- CFSICD (CFS / ICD - Container Freight Station) ----------------
    {"api_id": "CFSICD_01", "folder": "CFSICD", "payload": {}},

    # ---- MBPT (Mumbai Port Trust) --------------------------------------
    {"api_id": "MBPT_01", "folder": "MBPT", "payload": {}},
    {"api_id": "MBPT_02", "folder": "MBPT", "payload": {}},
    {"api_id": "MBPT_03", "folder": "MBPT", "payload": {}},

    # ---- VAHAN (Vehicle Registration - National) -----------------------
    {"api_id": "VAHAN_01", "folder": "VAHAN", "payload": {}},
    {"api_id": "VAHAN_02", "folder": "VAHAN", "payload": {}},
    {"api_id": "VAHAN_03", "folder": "VAHAN", "payload": {}},
    {"api_id": "VAHAN_04", "folder": "VAHAN", "payload": {}},
    {"api_id": "VAHAN_05", "folder": "VAHAN", "payload": {}},
    {"api_id": "VAHAN_06", "folder": "VAHAN", "payload": {}},

    # ---- IWAI (Inland Waterways Authority of India) --------------------
    {"api_id": "IWAI_01", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_02", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_03", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_04", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_05", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_06", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_07", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_08", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_09", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_10", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_11", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_12", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_13", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_14", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_15", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_16", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_17", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_18", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_19", "folder": "IWAI", "payload": {}},
    {"api_id": "IWAI_20", "folder": "IWAI", "payload": {}},

    # ---- IPORTMAN (Intelligent Port Management) ------------------------
    {"api_id": "IPORTMAN_01", "folder": "IPORTMAN", "payload": {}},
    {"api_id": "IPORTMAN_02", "folder": "IPORTMAN", "payload": {}},
    {"api_id": "IPORTMAN_03", "folder": "IPORTMAN", "payload": {}},

    # ---- FOIS (Freight Operations Information System - Railways) --------
    {"api_id": "FOIS_01", "folder": "FOIS", "payload": {}},
    {"api_id": "FOIS_02", "folder": "FOIS", "payload": {}},
    {"api_id": "FOIS_04", "folder": "FOIS", "payload": {}},

    # ---- CARBON (Carbon / Emissions Data) ------------------------------
    {"api_id": "CARBON_01", "folder": "CARBON", "payload": {}},
    {"api_id": "CARBON_02", "folder": "CARBON", "payload": {}},
    {"api_id": "CARBON_03", "folder": "CARBON", "payload": {}},
    {"api_id": "CARBON_04", "folder": "CARBON", "payload": {}},

    # ---- ADANI (Adani Ports) -------------------------------------------
    {"api_id": "ADANI_01", "folder": "ADANI", "payload": {}},
    {"api_id": "ADANI_02", "folder": "ADANI", "payload": {}},
    {"api_id": "ADANI_03", "folder": "ADANI", "payload": {}},

    # ---- ACCS (Air Cargo Community System) -----------------------------
    {"api_id": "ACCS_01", "folder": "ACCS", "payload": {}},
    {"api_id": "ACCS_02", "folder": "ACCS", "payload": {}},

    # ---- AAICLAS (AAI Cargo Logistics) ---------------------------------
    {"api_id": "AAICLAS_01", "folder": "AAICLAS", "payload": {}},
    {"api_id": "AAICLAS_02", "folder": "AAICLAS", "payload": {}},
]
