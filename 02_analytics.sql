-- Query 1: Daily Top 10 Congestion Hotspots
WITH TrafficCongestion AS (
    SELECT 
        description AS StreetName,
        DATE(sourceupdated) AS TrafficDate,
        jamfactor,
        speed_mps,
        freeflow_mps,
        ROUND(((freeflow_mps - speed_mps) / NULLIF(freeflow_mps, 0)) * 100, 2) AS SpeedDropPct,
        RANK() OVER(
            PARTITION BY DATE(sourceupdated) 
            ORDER BY jamfactor DESC, (freeflow_mps - speed_mps) DESC
        ) as CongestionRank
    FROM bucharesttraffic
    WHERE 
        description IS NOT NULL 
        AND description != '[null]' 
        AND confidence >= 0.8 -- Filter for high reliability data only
)
SELECT 
    StreetName,
    TrafficDate,
    jamfactor,
    speed_mps AS ActualSpeed_mps,
    SpeedDropPct AS SpeedReductionPercentage
FROM TrafficCongestion
WHERE CongestionRank <= 10
ORDER BY 
    TrafficDate DESC, 
    CongestionRank ASC;

-- Query 2: Rush Hour Analysis
SELECT 
    EXTRACT(HOUR FROM sourceupdated) AS HourOfDay,
    ROUND(AVG(jamfactor), 2) AS AvgJamFactor,
    ROUND(AVG(speed_mps), 2) AS AvgSpeed_mps,
    COUNT(*) AS TotalMeasurements
FROM bucharesttraffic
WHERE 
    confidence >= 0.7
GROUP BY 
    EXTRACT(HOUR FROM sourceupdated)
ORDER BY 
    AvgJamFactor DESC;