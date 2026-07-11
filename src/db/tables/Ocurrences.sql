SET search_path TO MiniMundo;


CREATE TABLE Ocurrences (
    tag INT NOT NULL ,
    date DATE NOT NULL,
    time TIME NOT NULL,
    type VARCHAR(50) NOT NULL,
    description varchar(255) NOT NULL
);

ALTER TABLE AuditedItems ADD FOREIGN KEY (item) REFERENCES Items (tag) ON DELETE CASCADE;
ALTER TABLE Ocurrences ADD PRIMARY KEY (tag, date, time);

-- select * from Items where tag = 1;
-- insert into ocurrences (tag, date, time, type, description) values ( 1 , '2026-07-10', '15:30:00', 'lost', 'pipipopo');
-- insert into ocurrences (tag, date, time, type, description) values ( 1 , '2026-07-10', '15:30:01', 'found', 'pipipopo');
-- insert into ocurrences (tag, date, time, type, description) values ( 1 , '2026-07-10', '15:30:02', 'maintenance', 'pipipopo');
-- insert into ocurrences (tag, date, time, type, description) values ( 1 , '2026-07-10', '15:30:03', 'return maintenance', 'pipipopo');
-- insert into ocurrences (tag, date, time, type, description) values ( 1 , '2026-07-10', '15:30:04', 'permission to travel', 'pipipopo');
-- insert into ocurrences (tag, date, time, type, description) values ( 1 , '2026-07-10', '15:30:05', 'return from travel', 'pipipopo');
