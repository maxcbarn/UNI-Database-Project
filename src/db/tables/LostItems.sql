SET search_path TO MiniMundo;


CREATE TABLE LostItems (
    audition INT NOT NULL,
    item INT NOT NULL 
);

ALTER TABLE LostItems ADD PRIMARY KEY (audition, item);
ALTER TABLE LostItems ADD FOREIGN KEY (audition) REFERENCES Audition (id);
ALTER TABLE LostItems ADD FOREIGN KEY (item) REFERENCES Items (tag) ON DELETE CASCADE;