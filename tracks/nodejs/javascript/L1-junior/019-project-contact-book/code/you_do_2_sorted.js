function list(contacts) {
  return contacts
    .toSorted((a, b) => a.name.localeCompare(b.name, "vi"))
    .map(({ name, phone }) => `${name}: ${phone}`);
}

const contacts = [
  { name: "Minh", phone: "0912345678" },
  { name: "Đức", phone: "0923456789" },
  { name: "An", phone: "0934567890" },
];
console.log(list(contacts).join("\n"));
