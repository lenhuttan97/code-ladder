CREATE TABLE emails (address text UNIQUE NOT NULL);
INSERT INTO emails VALUES ('a@x.vn') ON CONFLICT (address) DO NOTHING;
INSERT INTO emails VALUES ('a@x.vn') ON CONFLICT (address) DO NOTHING;
SELECT count(*) FROM emails;
