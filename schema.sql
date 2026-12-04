CREATE TABLE rooms(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE students(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    birthday DATE,
    room INTEGER NOT NULL,
    FOREIGN KEY(room) REFERENCES rooms(id),
    sex CHAR(1) NOT NULL, CHECK (sex IN ('M', 'F'))
);