export function loadConfig(env) {
  const missing = ["DATABASE_URL", "API_KEY"].filter((name) => !env[name]);
  if (missing.length > 0) {
    throw new Error(`Thiếu biến môi trường: ${missing.join(", ")}`);
  }

  const port = Number(env.PORT ?? 3000);
  if (!Number.isInteger(port) || port < 1 || port > 65535) {
    throw new Error(`PORT không hợp lệ: ${env.PORT}`);
  }

  return Object.freeze({
    port,
    databaseUrl: env.DATABASE_URL,
    apiKey: env.API_KEY,
    debug: env.DEBUG === "true",
  });
}
