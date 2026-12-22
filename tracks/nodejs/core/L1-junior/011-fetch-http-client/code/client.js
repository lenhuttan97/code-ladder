export async function getJson(url, { timeout = 2000 } = {}) {
  let response;
  try {
    response = await fetch(url, { signal: AbortSignal.timeout(timeout) });
  } catch (error) {
    const reason = error.name === "TimeoutError" ? "quá giờ" : "không kết nối được";
    throw new Error(`Gọi API thất bại: ${reason}`, { cause: error });
  }
  if (!response.ok) {
    throw new Error(`API trả về ${response.status}`);
  }
  return response.json();
}
