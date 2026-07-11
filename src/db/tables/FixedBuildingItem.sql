SET search_path TO MiniMundo;


CREATE TABLE FixedBuildingItem (
    item INT NOT NULL PRIMARY KEY REFERENCES Items(tag) ON DELETE CASCADE,
    building VARCHAR(50) NOT NULL 
);

ALTER TABLE FixedBuildingItem ADD FOREIGN KEY (building) REFERENCES Building (name);