// Thin API wrapper. Same-origin /api (nginx proxy in Docker, vite proxy in dev).

function getToken() {
  return localStorage.getItem("failsafe_token") || "";
}

async function request(path, { method = "GET", body } = {}) {
  const headers = { "Content-Type": "application/json" };
  const token = getToken();
  if (token) headers["Authorization"] = `Bearer ${token}`;

  const res = await fetch(`/api${path}`, {
    method,
    headers,
    credentials: "include",
    body: body ? JSON.stringify(body) : undefined,
  });

  let data = null;
  try {
    data = await res.json();
  } catch {
    data = {};
  }
  if (!res.ok) {
    const err = new Error(data.error || `Request failed (${res.status})`);
    err.data = data;
    throw err;
  }
  return data;
}

export const api = {
  register: (username, email, password) =>
    request("/register", { method: "POST", body: { username, email, password } }),
  login: (username, password) =>
    request("/login", { method: "POST", body: { username, password } }),
  me: () => request("/me"),
  logout: () => request("/logout", { method: "POST" }),
  unlock: (vaultPassword) =>
    request("/vault/unlock", { method: "POST", body: { vaultPassword } }),
  items: () => request("/vault/items"),
  addItem: (title, username, password) =>
    request("/vault/items", { method: "POST", body: { title, username, password } }),
  editItem: (id, title, username, password) =>
    request(`/vault/items/${id}`, { method: "PUT", body: { title, username, password } }),
  deleteItem: (id) => request(`/vault/items/${id}`, { method: "DELETE" }),
  share: (id) => request(`/vault/items/${id}/share`, { method: "POST" }),
  redeem: (code) => request("/redeem", { method: "POST", body: { code } }),
};

export { getToken };
