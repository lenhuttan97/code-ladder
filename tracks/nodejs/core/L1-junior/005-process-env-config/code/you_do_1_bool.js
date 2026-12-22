function toBoolean(text) {
  if (text === "true" || text === "1") return true;
  if (text === "false" || text === "0" || text === undefined) return false;
  throw new Error(`Không hiểu: ${text}`);
}

for (const text of ["1", "false", "yes"]) {
  try {
    console.log(toBoolean(text));
  } catch (error) {
    console.log(error.message);
  }
}
