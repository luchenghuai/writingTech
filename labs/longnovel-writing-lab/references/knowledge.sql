-- Schema v1. Each lab owns one database. Enable foreign_keys on every connection.
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS schema_version (
    version INTEGER PRIMARY KEY CHECK (version = 1)
);
INSERT OR IGNORE INTO schema_version VALUES (1);
CREATE TABLE IF NOT EXISTS data_points (
    id TEXT PRIMARY KEY,
    kind TEXT NOT NULL,
    label TEXT NOT NULL,
    source_uri TEXT,
    source_locator TEXT,
    content_sha256 TEXT,
    metadata_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS relations (
    from_id TEXT NOT NULL REFERENCES data_points(id),
    relation TEXT NOT NULL,
    to_id TEXT NOT NULL REFERENCES data_points(id),
    evidence_uri TEXT NOT NULL,
    metadata_json TEXT NOT NULL DEFAULT '{}',
    PRIMARY KEY (from_id, relation, to_id)
);
CREATE INDEX IF NOT EXISTS data_points_kind ON data_points(kind);
CREATE INDEX IF NOT EXISTS relations_target ON relations(to_id, relation);
