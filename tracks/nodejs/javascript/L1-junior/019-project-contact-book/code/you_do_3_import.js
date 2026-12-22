function merge(current, imported) {
  let nextId = current.reduce((max, { id }) => Math.max(max, id), 0) + 1;
  const result = [...current];
  for (const { name, phone } of imported) {
    if (!result.some((contact) => contact.phone === phone)) {
      result.push({ id: nextId, name, phone });
      nextId++;
    }
  }
  return result;
}

const merged = merge(
  [{ id: 1, name: "Lan", phone: "0901234567" }],
  [{ name: "Lan", phone: "0901234567" }, { name: "Tú", phone: "0922222222" }],
);
console.log(merged.length, merged.find(({ name }) => name === "Tú").id);
