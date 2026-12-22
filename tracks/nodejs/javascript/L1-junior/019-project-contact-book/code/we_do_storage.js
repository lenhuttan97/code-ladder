function removeContact(contacts, id) {
  return contacts.filter((contact) => contact.id !== id);
}

function save(contacts) {
  return JSON.stringify(contacts);
}

function load(text) {
  try {
    const data = JSON.parse(text);
    return Array.isArray(data) ? data : [];
  } catch (error) {
    return [];
  }
}

const contacts = [
  { id: 1, name: "Lan", phone: "0901234567" },
  { id: 2, name: "Minh", phone: "0912345678" },
];
const text = save(removeContact(contacts, 1));
console.log(text);
console.log(load(text)[0].name, load("hỏng").length, contacts.length);
