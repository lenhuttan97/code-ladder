const book = {
  title: "JavaScript",
  pages: 200,
  read: 50,
  progress() {
    return `${Math.round((this.read / this.pages) * 100)}%`;
  },
};
console.log(book.progress());
