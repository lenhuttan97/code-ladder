// module: solutions for the exercises
export const hashtags = (text) => Array.from(text.matchAll(/#([\p{L}\p{N}_]+)/gu), ([, tag]) => tag);

export const maskCard = (text) => text.replace(/\b(?:\d{4}[ -]?){3}(\d{4})\b/g, '**** **** **** $1');

export const camelToSnake = (name) => name.replace(/[A-Z]/g, (letter) => `_${letter.toLowerCase()}`);

export function parseDuration(text) {
  const match = text.match(/^(?:(?<hours>\d+)h)?(?:(?<minutes>\d+)m)?$/);
  if (match === null || text === '') {
    throw new TypeError(`bad duration: "${text}"`);
  }
  const { hours = 0, minutes = 0 } = match.groups;
  return Number(hours) * 60 + Number(minutes);
}
