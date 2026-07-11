SET search_path TO MiniMundo;


CREATE TABLE Room (
    building VARCHAR(50) NOT NULL,
    room INT NOT NULL 
);

ALTER TABLE Room ADD PRIMARY KEY (building, room);
ALTER TABLE Room ADD FOREIGN KEY (building) REFERENCES Building (name);