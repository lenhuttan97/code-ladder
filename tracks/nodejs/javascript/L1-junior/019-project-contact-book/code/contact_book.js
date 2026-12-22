function nextId(contacts) {
  return contacts.reduce((max, contact) => Math.max(max, contact.id), 0) + 1;
}

function addContact(contacts, { name = "", phone = "" }) {
  const cleanName = name.trim();
  const cleanPhone = phone.replaceAll(" ", "");

  if (cleanName === "") {
    return { ok: false, error: "Tên không được trống" };
  }
  if (!/^0\d{9}$/.test(cleanPhone)) {
    return { ok: false, error: `Số điện thoại không hợp lệ: ${phone}` };
  }
  if (contacts.some((contact) => contact.phone === cleanPhone)) {
    return { ok: false, error: `Số ${cleanPhone} đã có` };
  }

  const contact = { id: nextId(contacts), name: cleanName, phone: cleanPhone };
  return { ok: true, contacts: [...contacts, contact] };
}

function search(contacts, text) {
  const wanted = text.trim().toLowerCase();
  return contacts.filter(
    ({ name, phone }) => name.toLowerCase().includes(wanted) || phone.includes(wanted),
  );
}

let contacts = [];
const inputs = [
  { name: " Lan ", phone: "090 123 4567" },
  { name: "Minh", phone: "0912345678" },
  { name: "Lan Anh", phone: "0901234567" },
  { phone: "0933333333" },
  { name: "Tú", phone: "12ab" },
];

for (const input of inputs) {
  const result = addContact(contacts, input);
  if (result.ok) {
    contacts = result.contacts;
  } else {
    console.log("Từ chối:", result.error);
  }
}

console.log(contacts);
console.log("Tìm 'lan':", search(contacts, "lan").map(({ name }) => name));
console.log("Tìm '0912':", search(contacts, "0912").map(({ name }) => name));
