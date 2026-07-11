SET search_path TO MiniMundo;


CREATE VIEW AuditionOcurring AS 
    SELECT Audition.startDate, Audition.endDate, ItemsToAudited.item, Items.name, Items.status,
        CASE WHEN EXISTS (SELECT 1 FROM AuditedItems WHERE AuditedItems.item = ItemsToAudited.item AND AuditedItems.audition = Audition.id)
            THEN 'Yes' ELSE 'No' END AS "Is Audited"
        FROM Audition, ItemsToAudited, Items
            WHERE Audition.id = ItemsToAudited.audition AND ItemsToAudited.item = Items.tag AND Audition.endDate IS NULL;


CREATE VIEW AuditionOverview AS 
    SELECT Audition.startDate, Audition.endDate, ItemsToAudited.item AS Tag, Items.name, Items.status,
        CASE
            WHEN EXISTS (SELECT 1 FROM AuditedItems WHERE AuditedItems.item = ItemsToAudited.item AND AuditedItems.audition = Audition.id) THEN 'Found'
            WHEN EXISTS (SELECT 1 FROM LostItems WHERE LostItems.item = ItemsToAudited.item AND LostItems.audition = Audition.id) THEN 'Lost'
        END AS "Item Found/Lost"
        FROM Audition, ItemsToAudited, Items
            WHERE Audition.id = ItemsToAudited.audition AND ItemsToAudited.item = Items.tag AND Audition.endDate IS NOT NULL;

CREATE VIEW AuditSummary AS
    SELECT Audition.id, Audition.startDate, Audition.endDate,
        COUNT(DISTINCT ItemsToAudited.item) AS totalItems,
        COUNT(DISTINCT AuditedItems.item) AS foundItems,
        COUNT(DISTINCT LostItems.item) AS lostItems
        FROM Audition
            JOIN ItemsToAudited ON ItemsToAudited.audition = Audition.id
            LEFT JOIN AuditedItems ON AuditedItems.item = ItemsToAudited.item AND AuditedItems.audition = Audition.id
            LEFT JOIN LostItems ON LostItems.item = ItemsToAudited.item AND LostItems.audition = Audition.id
        GROUP BY Audition.id, Audition.startDate, Audition.endDate;


CREATE VIEW ItemsOverview AS
    SELECT * FROM Items;

CREATE VIEW ItemWithCategory AS
    SELECT Items.tag, Items.name, Items.dateOfAcquisition, Items.status, Items.description, Category.category
        FROM Items, Category
            WHERE Items.type = Category.id;


CREATE VIEW ItemLocation AS
    SELECT Items.tag, Items.name, Items.status,
        COALESCE(FixedRoomItem.building, FixedBuildingItem.building) AS building,
        FixedRoomItem.room
        FROM Items
            LEFT JOIN FixedRoomItem ON FixedRoomItem.item = Items.tag
            LEFT JOIN FixedBuildingItem ON FixedBuildingItem.item = Items.tag;


CREATE VIEW ItemOcurrenceHistory AS
    SELECT Items.tag, Items.name, Items.status,
        Ocurrences.date, Ocurrences.time, Ocurrences.type AS ocurrenceType, Ocurrences.description AS ocurrenceDescription
        FROM Items, Ocurrences
            WHERE Ocurrences.tag = Items.tag;


CREATE VIEW RoomInventory AS
    SELECT Building.name AS building, Building.type AS buildingType, Room.room,
        Items.tag, Items.name, Items.status
        FROM Building, Room, FixedRoomItem, Items
            WHERE Room.building = Building.name
            AND FixedRoomItem.building = Room.building
            AND FixedRoomItem.room = Room.room
            AND FixedRoomItem.item = Items.tag;
