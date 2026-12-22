function formatSize(bytes) {
  return bytes < 1024 ? `${bytes} B` : `${(bytes / 1024).toFixed(1)} KB`;
}

console.log(formatSize(900));
console.log(formatSize(2048));
