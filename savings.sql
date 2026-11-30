CREATE TABLE users (
    id SERIAL,
    name VARCHAR(50) NOT NULL
);

CREATE TABLE notes (
    id SERIAL,
    title VARCHAR(80) NOT NULL,
    content TEXT,
    creation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE tags (
    id SERIAL,
    name VARCHAR(50) NOT NULL
);

CREATE TABLE notes_tags (
    note_id SERIAL REFERENCES notes(id),
    tag_id SERIAL REFERENCES tags(id)
);