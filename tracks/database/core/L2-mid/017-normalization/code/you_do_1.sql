CREATE TABLE contacts (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE contact_phones (
    contact_id INTEGER NOT NULL REFERENCES contacts (id),
    phone TEXT NOT NULL,
    PRIMARY KEY (contact_id, phone)
);
INSERT INTO contacts VALUES (1, 'Lan'), (2, 'Minh');
INSERT INTO contact_phones VALUES (1, '0901'), (1, '0911'), (2, '0902');

SELECT contacts.name
FROM contacts
JOIN contact_phones ON contact_phones.contact_id = contacts.id
WHERE contact_phones.phone = '0911';
