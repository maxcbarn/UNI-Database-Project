SET search_path TO MiniMundo;


CREATE OR REPLACE FUNCTION UpdateItemStatusOnOcurrence()
RETURNS TRIGGER
SECURITY DEFINER
AS $$
DECLARE
    newItemStatus VARCHAR(50);
BEGIN
    IF NEW.type = 'lost' THEN
        newItemStatus := 'lost';
    ELSIF NEW.type = 'found' THEN
        newItemStatus := 'active';
    ELSIF NEW.type = 'maintenance' THEN
        newItemStatus := 'maintenance';
    ELSIF NEW.type = 'return maintenance' THEN
        newItemStatus := 'active';
    ELSIF NEW.type = 'permission to travel' THEN
        newItemStatus := 'traveling';
    ELSIF NEW.type = 'return from travel' THEN
        newItemStatus := 'active';
    ELSIF NEW.type = 'bought' THEN
        newItemStatus := 'active';
    END IF;

    UPDATE Items
    SET status = newItemStatus
    WHERE tag = NEW.tag;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;


CREATE TRIGGER ItemTrigger
AFTER INSERT ON Ocurrences
FOR EACH ROW
EXECUTE PROCEDURE UpdateItemStatusOnOcurrence();