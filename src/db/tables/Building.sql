SET search_path TO MiniMundo;


CREATE TABLE Building (
    name VARCHAR(50) NOT NULL,
    type VARCHAR(50) NOT NULL,
    adress VARCHAR(200) NOT NULL
);

ALTER TABLE Building ADD PRIMARY KEY (name);