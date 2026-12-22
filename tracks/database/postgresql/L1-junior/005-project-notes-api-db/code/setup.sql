CREATE TYPE note_status AS ENUM ('active', 'archived');
CREATE TABLE notes (
    id uuid PRIMARY KEY,
    owner_id int NOT NULL,
    title text NOT NULL CHECK (title <> ''),
    body text NOT NULL DEFAULT '',
    tags text[] NOT NULL DEFAULT '{}',
    display jsonb NOT NULL DEFAULT '{}',
    status note_status NOT NULL DEFAULT 'active',
    version int NOT NULL CHECK (version > 0)
);
CREATE INDEX notes_tags_idx ON notes USING gin (tags);

INSERT INTO notes (id, owner_id, title, tags, display, version) VALUES
    ('00000000-0000-0000-0000-000000000001', 1, 'Mua sữa', '{nhà}', '{"color": "vàng", "pinned": true}', 1),
    ('00000000-0000-0000-0000-000000000002', 1, 'Học index', '{học,sql}', '{"color": "xanh"}', 1),
    ('00000000-0000-0000-0000-000000000003', 2, 'Sơn tường', '{nhà}', '{}', 1);
