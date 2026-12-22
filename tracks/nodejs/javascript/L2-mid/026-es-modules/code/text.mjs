export const capitalize = (text) => text.charAt(0).toUpperCase() + text.slice(1);
export const initials = (name) => name.split(' ').map((word) => word[0]).join('');
