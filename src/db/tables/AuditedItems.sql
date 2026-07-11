SET search_path TO MiniMundo;


CREATE TABLE AuditedItems (
    audition INT NOT NULL,
    item INT NOT NULL 
);

ALTER TABLE AuditedItems ADD PRIMARY KEY (audition, item);
ALTER TABLE AuditedItems ADD FOREIGN KEY (audition) REFERENCES Audition (id);
ALTER TABLE AuditedItems ADD FOREIGN KEY (item) REFERENCES Items (tag) ON DELETE CASCADE;