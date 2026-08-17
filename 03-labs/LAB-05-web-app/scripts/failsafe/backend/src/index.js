import express from "express";
import cors from "cors";
import cookieParser from "cookie-parser";
import crypto from "crypto";
import { pool, waitForDb } from "./db.js";

const app = express();
const PORT = Number(process.env.PORT || 4000);

app.use(express.json());
app.use(cookieParser());
// VULN: reflect any origin + allow credentials -> very permissive CORS
app.use(
  cors({
    origin: (origin, cb) => cb(null, true),
    credentials: true,
  })
);

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------
function newToken() {
  return crypto.randomBytes(24).toString("hex");
}

// VULN: unsalted MD5 password hashing -> crackable with rockyou (hashcat -m 0).
function md5(value) {
  return crypto.createHash("md5").update(String(value)).digest("hex");
}

// Reads the session token from the (non-httpOnly) cookie or Authorization header.
async function getUserFromRequest(req) {
  let token = req.cookies?.session;
  const auth = req.headers.authorization;
  if (!token && auth && auth.startsWith("Bearer ")) {
    token = auth.slice(7);
  }
  if (!token) return null;
  const [rows] = await pool.query(
    "SELECT id, username, email FROM users WHERE auth_token = ? LIMIT 1",
    [token]
  );
  return rows[0] || null;
}

async function requireAuth(req, res, next) {
  const user = await getUserFromRequest(req);
  if (!user) return res.status(401).json({ error: "Not authenticated" });
  req.user = user;
  next();
}

// ---------------------------------------------------------------------------
// Auth
// ---------------------------------------------------------------------------
app.post("/api/register", async (req, res) => {
  const { username, email, password } = req.body || {};
  if (!username || !password) {
    return res.status(400).json({ error: "username and password are required" });
  }
  try {
    // Store the (weak, unsalted) MD5 hash. vault_password defaults to the same.
    const hash = md5(password);
    await pool.query(
      "INSERT INTO users (username, email, password, vault_password) VALUES (?, ?, ?, ?)",
      [username, email || "", hash, hash]
    );
    return res.json({ ok: true, message: "Account created. You can log in now." });
  } catch (err) {
    if (err.code === "ER_DUP_ENTRY") {
      return res.status(409).json({ error: "Username already taken" });
    }
    // VULN: verbose DB errors leaked to the client
    return res.status(500).json({ error: err.sqlMessage || err.message });
  }
});

/*
 * VULN 1 – Username enumeration:
 *   - unknown username        -> "Invalid credentials"
 *   - known username, bad pw   -> "Incorrect password"
 *
 * VULN 2 – SQL injection:
 *   The `username` value is concatenated straight into the SQL string.
 *   Verbose SQL errors are returned to the client (error-based SQLi),
 *   and UNION-based auth bypass is possible. The injected password column must
 *   hold MD5(chosen_password), e.g. for password "pwned" use its MD5
 *   (61a8f3...) -> md5('pwned') = '61a8f330...'; simplest is to inject the hash:
 *     username = ' UNION SELECT 1,'x','x',MD5('pwned'),MD5('pwned'),NULL,NOW() -- 
 *     password = pwned
 */
app.post("/api/login", async (req, res) => {
  const { username, password } = req.body || {};
  const sql = `SELECT * FROM users WHERE username = '${username}'`;
  let rows;
  try {
    [rows] = await pool.query(sql);
  } catch (err) {
    // VULN: leak the SQL error -> classic error-based SQL injection
    return res.status(500).json({ error: err.sqlMessage || err.message, sql });
  }

  if (!rows || rows.length === 0) {
    // No such user
    return res.status(401).json({ error: "Invalid credentials" });
  }

  const user = rows[0];
  if (String(user.password) !== md5(password)) {
    // User exists but password is wrong -> enumeration oracle
    return res.status(401).json({ error: "Incorrect password" });
  }

  const token = newToken();
  await pool.query("UPDATE users SET auth_token = ? WHERE id = ?", [token, user.id]);

  // VULN: token in a NON-httpOnly cookie -> stealable via XSS document.cookie
  res.cookie("session", token, { httpOnly: false, sameSite: "lax" });
  return res.json({
    ok: true,
    token,
    user: { id: user.id, username: user.username, email: user.email },
  });
});

app.get("/api/me", requireAuth, (req, res) => {
  res.json({ user: req.user });
});

app.post("/api/logout", requireAuth, async (req, res) => {
  await pool.query("UPDATE users SET auth_token = NULL WHERE id = ?", [req.user.id]);
  res.clearCookie("session");
  res.json({ ok: true });
});

// ---------------------------------------------------------------------------
// Vault
// ---------------------------------------------------------------------------
app.post("/api/vault/unlock", requireAuth, async (req, res) => {
  const { vaultPassword } = req.body || {};
  const [rows] = await pool.query(
    "SELECT vault_password FROM users WHERE id = ? LIMIT 1",
    [req.user.id]
  );
  if (!rows[0] || String(rows[0].vault_password) !== md5(vaultPassword)) {
    return res.status(401).json({ error: "Wrong vault password" });
  }
  res.json({ ok: true });
});

app.get("/api/vault/items", requireAuth, async (req, res) => {
  const [rows] = await pool.query(
    "SELECT id, owner_id, title, username, password, created_at FROM vault_items WHERE owner_id = ? ORDER BY id DESC",
    [req.user.id]
  );
  res.json({ items: rows });
});

/*
 * VULN 3 – Stored XSS:
 *   title / username / password are stored verbatim (no sanitisation) and the
 *   frontend renders them with dangerouslySetInnerHTML. Because shared items are
 *   COPIED into another user's vault, the payload executes cross-account.
 */
app.post("/api/vault/items", requireAuth, async (req, res) => {
  const { title, username, password } = req.body || {};
  if (!title) return res.status(400).json({ error: "title is required" });
  const [result] = await pool.query(
    "INSERT INTO vault_items (owner_id, title, username, password) VALUES (?, ?, ?, ?)",
    [req.user.id, title, username || "", password || ""]
  );
  res.json({ ok: true, id: result.insertId });
});

app.put("/api/vault/items/:id", requireAuth, async (req, res) => {
  const { title, username, password } = req.body || {};
  // NOTE: ownership IS checked here, edit is not the intended vuln.
  const [rows] = await pool.query(
    "SELECT id FROM vault_items WHERE id = ? AND owner_id = ?",
    [req.params.id, req.user.id]
  );
  if (!rows[0]) return res.status(404).json({ error: "Item not found" });
  await pool.query(
    "UPDATE vault_items SET title = ?, username = ?, password = ? WHERE id = ?",
    [title, username, password, req.params.id]
  );
  res.json({ ok: true });
});

app.delete("/api/vault/items/:id", requireAuth, async (req, res) => {
  await pool.query(
    "DELETE FROM vault_items WHERE id = ? AND owner_id = ?",
    [req.params.id, req.user.id]
  );
  res.json({ ok: true });
});

// Create a 6-digit share code for one of your items.
app.post("/api/vault/items/:id/share", requireAuth, async (req, res) => {
  const [rows] = await pool.query(
    "SELECT id FROM vault_items WHERE id = ? AND owner_id = ?",
    [req.params.id, req.user.id]
  );
  if (!rows[0]) return res.status(404).json({ error: "Item not found" });

  // VULN: predictable, short code space -> brute-forceable / enumerable
  const code = String(Math.floor(100000 + Math.random() * 900000));
  await pool.query(
    "INSERT INTO shares (item_id, share_code, created_by) VALUES (?, ?, ?)",
    [req.params.id, code, req.user.id]
  );
  res.json({ ok: true, code });
});

/*
 * VULN 4 – IDOR  (+ another SQL injection):
 *   Any authenticated user can redeem ANY 6-digit code. There is no check that
 *   the share was meant for them, so codes can be enumerated with FFUF to pull
 *   other users' vault items into your own vault.
 *
 *   The `code` is also concatenated straight into SQL -> SQL injection that
 *   RETURNS DATA. Great target for sqlmap / UNION to dump the users table:
 *     code = ' UNION SELECT id, password, id FROM users -- 
 */
app.post("/api/redeem", requireAuth, async (req, res) => {
  const { code } = req.body || {};
  const sql = `SELECT item_id, share_code FROM shares WHERE share_code = '${code}'`;
  let rows;
  try {
    [rows] = await pool.query(sql);
  } catch (err) {
    return res.status(500).json({ error: err.sqlMessage || err.message, sql });
  }
  if (!rows || rows.length === 0) {
    return res.status(404).json({ error: "Invalid code" });
  }

  const itemId = rows[0].item_id;
  // VULN: no ownership / authorization check whatsoever
  const [items] = await pool.query(
    "SELECT title, username, password FROM vault_items WHERE id = ?",
    [itemId]
  );
  if (!items[0]) {
    // Could be a UNION-injected row whose item_id doesn't exist -> still leak it
    return res.json({ ok: true, leaked: rows });
  }

  const item = items[0];
  const [result] = await pool.query(
    "INSERT INTO vault_items (owner_id, title, username, password) VALUES (?, ?, ?, ?)",
    [req.user.id, item.title, item.username, item.password]
  );
  res.json({ ok: true, id: result.insertId, item });
});

app.get("/api/health", (req, res) => res.json({ ok: true }));

waitForDb().then(() => {
  app.listen(PORT, () => console.log(`[failsafe] backend listening on :${PORT}`));
});
