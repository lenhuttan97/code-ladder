const toList = (text) => text.split(",").map((item) => item.trim()).filter((item) => item !== "");

console.log(toList("a.vn, b.vn,"));
