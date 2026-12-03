CREATE TABLE scans (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    input_text TEXT,

    scan_type TEXT,

    score INTEGER,

    risk_level TEXT,

    scan_date DATETIME
);
