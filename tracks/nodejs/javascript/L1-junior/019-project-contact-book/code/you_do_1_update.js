function updatePhone(contacts, id, phone) {
  return contacts.map((contact) => (contact.id === id ? { ...contact, phone } : contact));
}

const contacts = [
  { id: 1, name: "Lan", phone: "0901234567" },
  { id: 2, name: "Minh", phone: "0912345678" },
];
console.log(updatePhone(contacts, 1, "0999999999")[0].phone, contacts[0].phone);
