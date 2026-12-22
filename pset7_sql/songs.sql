-- PSet 7: Songs - anhduc777
-- Work with the songs database

CREATE TABLE songs (
    id INTEGER,
    name TEXT,
    artist TEXT,
    album TEXT,
    FOREIGN KEY (album) REFERENCES albums(id)
);
