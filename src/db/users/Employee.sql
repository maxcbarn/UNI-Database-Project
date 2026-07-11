SET search_path TO MiniMundo;

DROP USER IF EXISTS Employee;

CREATE USER Employee WITH PASSWORD '123';
ALTER ROLE Employee SET search_path TO MiniMundo;

GRANT CONNECT ON DATABASE pbd TO Employee;
GRANT USAGE ON SCHEMA MiniMundo TO Employee;

GRANT SELECT ON
    ItemWithCategory,
    ItemLocation,
    ItemOcurrenceHistory,
    RoomInventory,
    AuditionOcurring
TO Employee;


GRANT SELECT ON Items, Audition, ItemsToAudited, AuditedItems TO Employee;

GRANT EXECUTE ON PROCEDURE OccurrencesProcedure(INT, VARCHAR, VARCHAR) TO Employee;
GRANT EXECUTE ON PROCEDURE AuditItem(INT) TO Employee;