SET search_path TO MiniMundo;


CREATE TABLE FixedRoomItem (
    item INT NOT NULL PRIMARY KEY REFERENCES Items(tag) ON DELETE CASCADE,
    building VARCHAR(50) NOT NULL,
    room INT NOT NULL 
);

ALTER TABLE FixedRoomItem ADD FOREIGN KEY (building, room) REFERENCES Room (building, room);