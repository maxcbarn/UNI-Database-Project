SET search_path TO MiniMundo;


CREATE OR REPLACE PROCEDURE CreateItem( p_name VARCHAR(100), p_description VARCHAR(300), p_type INT )
LANGUAGE plpgsql
SECURITY DEFINER
AS $$
DECLARE
    v_tag INT;
BEGIN
    INSERT INTO Items (name, description, type, dateOfAcquisition, status) VALUES
        (p_name, p_description, p_type, CURRENT_DATE, 'active')
        RETURNING tag INTO v_tag;

    INSERT INTO Ocurrences (tag, date, time, type, description) VALUES
        (v_tag, CURRENT_DATE, CURRENT_TIME, 'bought', 'Item bought');
END;
$$;


CREATE OR REPLACE PROCEDURE UpdateItem( p_tag INT, p_name VARCHAR(100), p_description VARCHAR(300), p_type INT )
LANGUAGE plpgsql
SECURITY DEFINER
AS $$
BEGIN
    UPDATE Items SET
        name = p_name,
        description = p_description,
        type = p_type
    WHERE Items.tag = p_tag;
END;
$$;


CREATE OR REPLACE PROCEDURE DeleteItem( p_tag INT )
LANGUAGE plpgsql
SECURITY DEFINER
AS $$
BEGIN
    DELETE FROM Items
    WHERE Items.tag = p_tag;
END;
$$;