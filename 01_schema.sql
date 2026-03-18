CREATE TABLE bucharesttraffic (
    -- BIGSERIAL used to prevent integer overflow for 9M+ records
    recordid BIGSERIAL PRIMARY KEY,
    sourceupdated TIMESTAMP NOT NULL,
    description TEXT,
    length_m DECIMAL(10, 2),
    points TEXT, 
    freeflow_mps DECIMAL(5, 2),
    speed_mps DECIMAL(5, 2),
    jamfactor DECIMAL(4, 2),
    confidence DECIMAL(4, 2)
);