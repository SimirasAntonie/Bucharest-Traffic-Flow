-- Partial index targeting high congestion queries (reduces index disk size significantly)
CREATE INDEX idx_bucharest_heavy_traffic 
ON bucharesttraffic(sourceupdated DESC, description) 
WHERE jamfactor >= 8.0 AND confidence >= 0.8;

-- Time-series index to prevent in-memory sorts for temporal queries
CREATE INDEX idx_bucharest_timeline 
ON bucharesttraffic(sourceupdated DESC);

-- Composite index for the Rush Hour aggregation query
CREATE INDEX idx_bucharest_confidence_time
ON bucharesttraffic(confidence, sourceupdated);

EXPLAIN ANALYZE
SELECT description, sourceupdated, jamfactor, speed_mps
FROM bucharesttraffic 
WHERE jamfactor >= 8.5 AND confidence >= 0.9
ORDER BY sourceupdated DESC
LIMIT 50;