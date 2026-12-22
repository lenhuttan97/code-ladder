function toSlug(text) {
  return text
    .toLowerCase()
    .replaceAll("đ", "d")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .split(" ")
    .filter((word) => word !== "")
    .join("-");
}

console.log(toSlug("Học Lập Trình  JavaScript"));
