/**
 * ROEYA Shared API Client Helper
 * Centralizes JSON fetch error handling across Interior Design & Furniture Estimator modules.
 */
(function (global) {
  async function apiRequest(url, options = {}) {
    const response = await fetch(url, options);
    const contentType = response.headers.get("content-type") || "";
    const isJson = contentType.includes("application/json");
    const data = isJson ? await response.json() : await response.text();
    if (!response.ok) {
      const msg =
        (isJson && (data.error || data.message)) ||
        `Request failed with status ${response.status}`;
      const err = new Error(msg);
      err.status = response.status;
      err.payload = data;
      throw err;
    }
    return data;
  }

  global.RoeyaApi = {
    request: apiRequest,
  };
})(window);
