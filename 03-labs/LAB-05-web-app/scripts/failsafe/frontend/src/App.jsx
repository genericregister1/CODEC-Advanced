import React, { useEffect, useState } from "react";
import { api, getToken } from "./api.js";

export default function App() {
  const [user, setUser] = useState(null);
  const [booting, setBooting] = useState(true);

  useEffect(() => {
    if (!getToken()) {
      setBooting(false);
      return;
    }
    api
      .me()
      .then((d) => setUser(d.user))
      .catch(() => localStorage.removeItem("failsafe_token"))
      .finally(() => setBooting(false));
  }, []);

  if (booting) return <div className="center muted">Loading…</div>;

  return (
    <div className="app">
      <header className="topbar">
        <div className="brand">
          <span className="logo">🔐</span> FailSafe
          <span className="tag">password manager</span>
        </div>
        {user && (
          <div className="userbox">
            <span className="muted">signed in as</span> <b>{user.username}</b>
            <button
              className="ghost"
              onClick={async () => {
                await api.logout().catch(() => {});
                localStorage.removeItem("failsafe_token");
                setUser(null);
              }}
            >
              Log out
            </button>
          </div>
        )}
      </header>

      {!user ? <Auth onAuth={setUser} /> : <Dashboard user={user} />}

      <footer className="footer muted">
        FailSafe — intentionally vulnerable training app. Do not use real
        credentials.
      </footer>
    </div>
  );
}

// ---------------------------------------------------------------------------
// Auth (login / register)
// ---------------------------------------------------------------------------
function Auth({ onAuth }) {
  const [mode, setMode] = useState("login");
  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState(null);
  const [busy, setBusy] = useState(false);

  async function submit(e) {
    e.preventDefault();
    setMsg(null);
    setBusy(true);
    try {
      if (mode === "register") {
        await api.register(username, email, password);
        setMsg({ type: "ok", text: "Account created — you can log in now." });
        setMode("login");
      } else {
        const d = await api.login(username, password);
        localStorage.setItem("failsafe_token", d.token);
        onAuth(d.user);
      }
    } catch (err) {
      setMsg({ type: "err", text: err.message });
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="card auth">
      <div className="tabs">
        <button
          className={mode === "login" ? "active" : ""}
          onClick={() => setMode("login")}
        >
          Log in
        </button>
        <button
          className={mode === "register" ? "active" : ""}
          onClick={() => setMode("register")}
        >
          Create account
        </button>
      </div>

      <form onSubmit={submit}>
        <label>Username</label>
        <input value={username} onChange={(e) => setUsername(e.target.value)} autoFocus />

        {mode === "register" && (
          <>
            <label>Email</label>
            <input value={email} onChange={(e) => setEmail(e.target.value)} />
          </>
        )}

        <label>Password</label>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <button className="primary" disabled={busy}>
          {mode === "login" ? "Log in" : "Create account"}
        </button>
      </form>

      {msg && <div className={`note ${msg.type}`}>{msg.text}</div>}
    </div>
  );
}

// ---------------------------------------------------------------------------
// Dashboard (welcome + vault)
// ---------------------------------------------------------------------------
function Dashboard({ user }) {
  const [unlocked, setUnlocked] = useState(false);
  const [vaultPassword, setVaultPassword] = useState("");
  const [vaultMsg, setVaultMsg] = useState(null);
  const [items, setItems] = useState([]);

  async function loadItems() {
    try {
      const d = await api.items();
      setItems(d.items);
    } catch {
      setItems([]);
    }
  }

  async function toggleVault() {
    setVaultMsg(null);
    if (unlocked) {
      setUnlocked(false);
      setItems([]);
      setVaultPassword("");
      return;
    }
    try {
      await api.unlock(vaultPassword);
      setUnlocked(true);
      await loadItems();
    } catch (err) {
      setVaultMsg(err.message);
    }
  }

  return (
    <div className="dashboard">
      <section className="card welcome">
        <h1>Welcome, {user.username} 👋</h1>
        <p>
          <b>FailSafe</b> keeps your passwords in an encrypted vault. Unlock the
          vault with your <b>vault password</b> to view and manage stored items.
        </p>
        <ul>
          <li>🔓 Unlock the vault to see your items.</li>
          <li>➕ Add credentials (title, username, password).</li>
          <li>🤝 Share an item — you get a 6-digit code to give to a friend.</li>
          <li>📥 Got a code? Paste it at the bottom to add the shared item.</li>
        </ul>
      </section>

      <section className="card">
        <h2>Vault</h2>
        <div className="vault-lock">
          <input
            type="password"
            placeholder="Vault password"
            value={vaultPassword}
            disabled={unlocked}
            onChange={(e) => setVaultPassword(e.target.value)}
          />
          <button className={unlocked ? "danger" : "primary"} onClick={toggleVault}>
            {unlocked ? "Lock Vault" : "Unlock Vault"}
          </button>
        </div>
        {vaultMsg && <div className="note err">{vaultMsg}</div>}
      </section>

      {unlocked && (
        <>
          <AddItem onAdded={loadItems} />
          <VaultList items={items} reload={loadItems} />
          <Redeem onRedeemed={loadItems} />
        </>
      )}
    </div>
  );
}

function AddItem({ onAdded }) {
  const [title, setTitle] = useState("");
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [busy, setBusy] = useState(false);

  async function add(e) {
    e.preventDefault();
    if (!title) return;
    setBusy(true);
    try {
      await api.addItem(title, username, password);
      setTitle("");
      setUsername("");
      setPassword("");
      await onAdded();
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="card">
      <h2>Add new vault item</h2>
      <form className="grid3" onSubmit={add}>
        <input placeholder="Title" value={title} onChange={(e) => setTitle(e.target.value)} />
        <input placeholder="Username" value={username} onChange={(e) => setUsername(e.target.value)} />
        <input placeholder="Password" value={password} onChange={(e) => setPassword(e.target.value)} />
        <button className="primary" disabled={busy}>Add Item</button>
      </form>
    </section>
  );
}

function VaultList({ items, reload }) {
  return (
    <section className="card">
      <h2>Your vault</h2>
      {items.length === 0 && <div className="muted">No items yet.</div>}
      <div className="items">
        {items.map((it) => (
          <VaultItem key={it.id} item={it} reload={reload} />
        ))}
      </div>
    </section>
  );
}

function VaultItem({ item, reload }) {
  const [editing, setEditing] = useState(false);
  const [title, setTitle] = useState(item.title);
  const [username, setUsername] = useState(item.username);
  const [password, setPassword] = useState(item.password);
  const [shareCode, setShareCode] = useState(null);

  async function saveEdit() {
    await api.editItem(item.id, title, username, password);
    setEditing(false);
    await reload();
  }

  async function doShare() {
    const d = await api.share(item.id);
    setShareCode(d.code);
  }

  if (editing) {
    return (
      <div className="item editing">
        <input value={title} onChange={(e) => setTitle(e.target.value)} />
        <input value={username} onChange={(e) => setUsername(e.target.value)} />
        <input value={password} onChange={(e) => setPassword(e.target.value)} />
        <div className="actions">
          <button className="primary" onClick={saveEdit}>Save</button>
          <button className="ghost" onClick={() => setEditing(false)}>Cancel</button>
        </div>
      </div>
    );
  }

  return (
    <div className="item">
      <div className="item-fields">
        {/* VULN: stored XSS — fields rendered as raw HTML, never sanitised. */}
        <div className="field">
          <span className="k">Title</span>
          <span className="v" dangerouslySetInnerHTML={{ __html: item.title }} />
        </div>
        <div className="field">
          <span className="k">Username</span>
          <span className="v" dangerouslySetInnerHTML={{ __html: item.username }} />
        </div>
        <div className="field">
          <span className="k">Password</span>
          <span className="v" dangerouslySetInnerHTML={{ __html: item.password }} />
        </div>
      </div>
      <div className="actions">
        <button className="ghost" onClick={() => setEditing(true)}>Edit</button>
        <button className="ghost" onClick={doShare}>Share</button>
        <button className="danger" onClick={async () => { await api.deleteItem(item.id); await reload(); }}>
          Delete
        </button>
      </div>
      {shareCode && (
        <div className="note ok">
          Share code: <b className="code">{shareCode}</b> — give it to a friend.
        </div>
      )}
    </div>
  );
}

function Redeem({ onRedeemed }) {
  const [code, setCode] = useState("");
  const [msg, setMsg] = useState(null);

  async function add(e) {
    e.preventDefault();
    setMsg(null);
    try {
      await api.redeem(code);
      setMsg({ type: "ok", text: "Shared item added to your vault." });
      setCode("");
      await onRedeemed();
    } catch (err) {
      setMsg({ type: "err", text: err.message });
    }
  }

  return (
    <section className="card">
      <h2>Add shared item</h2>
      <p className="muted">Enter a 6-digit code someone shared with you.</p>
      <form className="redeem" onSubmit={add}>
        <input
          placeholder="000000"
          maxLength={6}
          value={code}
          onChange={(e) => setCode(e.target.value)}
        />
        <button className="primary">Add Item</button>
      </form>
      {msg && <div className={`note ${msg.type}`}>{msg.text}</div>}
    </section>
  );
}
