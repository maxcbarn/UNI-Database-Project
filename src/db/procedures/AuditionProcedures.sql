SET search_path TO MiniMundo;

CREATE OR REPLACE PROCEDURE InitateAudition()
LANGUAGE plpgsql
SECURITY DEFINER
AS $$
DECLARE
    v_id INT;
BEGIN
    IF EXISTS (SELECT 1 FROM Audition WHERE endDate IS NULL) THEN
        RAISE EXCEPTION 'There is already an active audition.';
    END IF;

    INSERT INTO Audition (startDate, endDate) VALUES (CURRENT_DATE, NULL)
        RETURNING id INTO v_id;

    INSERT INTO ItemsToAudited (audition, item)
        SELECT v_id, tag FROM Items WHERE status = 'active';
END;
$$;


CREATE OR REPLACE PROCEDURE AuditItem( p_tag INT )
LANGUAGE plpgsql
SECURITY DEFINER
AS $$
DECLARE
    v_status VARCHAR(50);
    v_audition INT;
BEGIN
    v_audition := (SELECT id FROM Audition WHERE endDate IS NULL);
    IF v_audition IS NULL THEN
        RAISE EXCEPTION 'No active audition found.';
    END IF;

    v_status := (SELECT status FROM Items WHERE tag = p_tag);
    IF v_status IS NULL THEN
        RAISE EXCEPTION 'Item % not found.', p_tag;
    END IF;

    IF v_status = 'lost' THEN
        CALL OccurrencesProcedure(p_tag, 'found', 'Item found during audit ' || to_char(current_date, 'YYYY-MM-DD'));
        INSERT INTO ItemsToAudited (audition, item) VALUES (v_audition, p_tag)
            ON CONFLICT DO NOTHING;
    END IF;

    INSERT INTO AuditedItems (item, audition) VALUES (p_tag, v_audition)
        ON CONFLICT DO NOTHING;
END;
$$;


CREATE OR REPLACE PROCEDURE FinalizeAudition()
LANGUAGE plpgsql
SECURITY DEFINER
AS $$
DECLARE
    v_audition INT;
    v_ocurrenceString VARCHAR(255);
BEGIN
    v_audition := (SELECT id FROM Audition WHERE endDate IS NULL);

    IF v_audition IS NULL THEN
        RAISE EXCEPTION 'No active audition found.';
    END IF;

    v_ocurrenceString := 'Item lost during audition of ' || to_char(current_date, 'YYYY-MM-DD');

    INSERT INTO LostItems (item, audition)
        SELECT item, v_audition FROM ItemsToAudited
        WHERE audition = v_audition AND item NOT IN (SELECT item FROM AuditedItems WHERE audition = v_audition);
    INSERT INTO Ocurrences (tag, date, time, type, description)
        SELECT item, CURRENT_DATE, CURRENT_TIME, 'lost', v_ocurrenceString FROM ItemsToAudited
        WHERE audition = v_audition AND item NOT IN (SELECT item FROM AuditedItems WHERE audition = v_audition);
    UPDATE Audition SET endDate = CURRENT_DATE WHERE id = v_audition;
END;
$$;