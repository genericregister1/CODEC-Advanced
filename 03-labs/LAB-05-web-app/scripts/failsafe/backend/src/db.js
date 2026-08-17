import mysql from "mysql2/promise";

const config = {
  host: process.env.DB_HOST || "localhost",
  port: Number(process.env.DB_PORT || 3306),
  user: process.env.DB_USER || "root",
  password: process.env.DB_PASSWORD || "rootpw",
  database: process.env.DB_NAME || "failsafe",
  // VULN: stacked queries enabled -> makes SQL injection far more powerful
  multipleStatements: true,
  waitForConnections: true,
  connectionLimit: 10,
};

export const pool = mysql.createPool(config);

// Wait for the DB to be ready (compose healthcheck usually handles this, but be safe).
export async function waitForDb(retries = 30) {
  for (let i = 0; i < retries; i++) {
    try {
      const conn = await pool.getConnection();
      await conn.ping();
      conn.release();
      console.log("[db] connected");
      return;
    } catch (err) {
      console.log(`[db] not ready yet (${i + 1}/${retries})...`);
      await new Promise((r) => setTimeout(r, 2000));
    }
  }
  throw new Error("Could not connect to the database");
}
