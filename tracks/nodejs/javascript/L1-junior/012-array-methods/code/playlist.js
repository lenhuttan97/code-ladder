const songs = ["Mưa", "Đêm", "Suối", "Biển", "Ánh trăng"];

console.log("Hai bài đầu:", songs.slice(0, 2).join(" - "));

const removed = songs.splice(1, 2, "Gió");
console.log("Bỏ:", removed);
console.log("Còn:", songs);

console.log("Có Biển?", songs.includes("Biển"));
console.log("Bài dài:", songs.find((song) => song.length > 4));

const sorted = songs.toSorted((a, b) => a.localeCompare(b, "vi"));
console.log(sorted.join(", "));
console.log("Thứ tự gốc:", songs.join(", "));
