/** Exercise 1: list what deserves a look in a package-lock.json. */
export function auditLock(lock) {
  const findings = [];
  for (const [path, entry] of Object.entries(lock.packages)) {
    if (path === '' || entry.link) continue;
    const name = path.split('node_modules/').at(-1);
    if (entry.hasInstallScript) findings.push(`${name}: runs a script on install`);
    if (entry.resolved && !entry.resolved.startsWith('https://registry.npmjs.org/')) {
      findings.push(`${name}: comes from ${new URL(entry.resolved).host || entry.resolved}`);
    }
    if (entry.resolved?.startsWith('http') && !entry.integrity) findings.push(`${name}: no integrity hash`);
  }
  return findings;
}
