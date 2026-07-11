SET search_path TO MiniMundo;

DROP USER IF EXISTS Auditor;

CREATE USER Auditor WITH PASSWORD '123';
ALTER ROLE Auditor SET search_path TO MiniMundo;

GRANT CONNECT ON DATABASE pbd TO Auditor;
GRANT USAGE ON SCHEMA MiniMundo TO Auditor;

GRANT SELECT ON
    ItemWithCategory,
    ItemLocation,
    ItemOcurrenceHistory,
    RoomInventory,
    AuditionOcurring,
    AuditionOverview,
    AuditSummary,
    ItemsOverview
TO Auditor;

GRANT SELECT ON Items, Audition, ItemsToAudited, AuditedItems, LostItems, Category TO Auditor;

GRANT EXECUTE ON PROCEDURE OccurrencesProcedure(INT, VARCHAR, VARCHAR) TO Auditor;
GRANT EXECUTE ON PROCEDURE AuditItem(INT) TO Auditor;
GRANT EXECUTE ON PROCEDURE InitateAudition() TO Auditor;
GRANT EXECUTE ON PROCEDURE FinalizeAudition() TO Auditor;
GRANT EXECUTE ON PROCEDURE CreateItem(VARCHAR, VARCHAR, INT) TO Auditor;
GRANT EXECUTE ON PROCEDURE UpdateItem(INT, VARCHAR, VARCHAR, INT) TO Auditor;
GRANT EXECUTE ON PROCEDURE DeleteItem(INT) TO Auditor;