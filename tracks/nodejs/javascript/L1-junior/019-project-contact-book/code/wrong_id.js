let contacts = [{ id: 1 }, { id: 2 }, { id: 3 }];
contacts = contacts.filter((contact) => contact.id !== 1);
contacts = [...contacts, { id: contacts.length + 1 }];
console.log(contacts.map((contact) => contact.id));
