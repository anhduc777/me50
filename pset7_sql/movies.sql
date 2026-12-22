-- PSet 7: Movies - anhduc777
-- Work with the movies database (SQLite)

-- Tasks:
-- 1. Create table, insert data, query results
-- 2. Filter by year, rating, title
-- 3. Join stars and directors tables

CREATE TABLE movies (
    id INTEGER NOT NULL,
    title TEXT NOT NULL,
    year NUMERIC,
    PRIMARY KEY(id)
);

CREATE TABLE ratings (
    movie_id INTEGER NOT NULL,
    rating REAL,
    PRIMARY KEY(movie_id),
    FOREIGN KEY(movie_id) REFERENCES movies(id)
);
