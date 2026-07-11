SET search_path TO MiniMundo;


CREATE TABLE ItemsToAudited (
    audition INT NOT NULL,
    item INT NOT NULL 
);

ALTER TABLE ItemsToAudited ADD PRIMARY KEY (audition, item);
ALTER TABLE ItemsToAudited ADD FOREIGN KEY (audition) REFERENCES Audition (id);
ALTER TABLE ItemsToAudited ADD FOREIGN KEY (item) REFERENCES Items (tag) ON DELETE CASCADE;