export const pipe = (...steps) => (input) => steps.reduce((value, step) => step(value), input);

const trim = (text) => text.trim();
const lower = (text) => text.toLowerCase();
const removeAccents = (text) => text.normalize('NFD').replace(/\p{Diacritic}/gu, '').replace(/đ/g, 'd');
const dashes = (text) => text.replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

export const slugify = pipe(trim, lower, removeAccents, dashes);

console.log(slugify('  Đọc Sách Mỗi Ngày! '));
