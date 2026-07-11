SET search_path TO MiniMundo;

CREATE OR REPLACE PROCEDURE OccurrencesProcedure(p_tag INT, p_type VARCHAR(50), p_description VARCHAR(255))
LANGUAGE plpgsql
SECURITY DEFINER
AS $$
BEGIN
    INSERT INTO Ocurrences (tag, date, time, type, description) VALUES
        (p_tag, CURRENT_DATE, CURRENT_TIME, p_type, p_description);
END;
$$;