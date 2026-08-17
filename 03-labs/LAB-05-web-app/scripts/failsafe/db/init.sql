-- FailSafe – DELIBERATELY VULNERABLE schema & seed data (educational use only)

CREATE DATABASE IF NOT EXISTS failsafe;
USE failsafe;

-- Passwords are stored as UNSALTED MD5 on purpose: after dumping them via SQLi
-- they are trivially crackable with rockyou.txt (hashcat -m 0 / john).
CREATE TABLE IF NOT EXISTS users (
  id            INT AUTO_INCREMENT PRIMARY KEY,
  username      VARCHAR(64)  NOT NULL UNIQUE,
  email         VARCHAR(128) NOT NULL,
  password      VARCHAR(128) NOT NULL,
  vault_password VARCHAR(128) NOT NULL,
  auth_token    VARCHAR(128) DEFAULT NULL,
  created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS vault_items (
  id         INT AUTO_INCREMENT PRIMARY KEY,
  owner_id   INT NOT NULL,
  title      TEXT NOT NULL,
  username   TEXT,
  password   TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- A share gives a 6-digit code that maps to a vault item.
CREATE TABLE IF NOT EXISTS shares (
  id         INT AUTO_INCREMENT PRIMARY KEY,
  item_id    INT NOT NULL,
  share_code CHAR(6) NOT NULL UNIQUE,
  created_by INT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ---------------------------------------------------------------------------
-- Seed users (victims for enumeration / IDOR / SQLi / hash-cracking practice)
-- Passwords are MD5(plaintext). The plaintexts all exist in rockyou.txt:
--   admin   = password123   (482c811da5d5b4bc6d497ffa98491e38)
--   alice   = princess      (8afa847f50a716e64932d995c8e7435a)
--   bob     = letmein       (0d107d09f5bbe40cade3de5c71e9e9b7)
--   charlie = superman      (84d961568a65073a3bcf0eb216b2a576)
-- ---------------------------------------------------------------------------
INSERT INTO users (username, email, password, vault_password) VALUES
  ('admin',  'admin@failsafe.local',  '482c811da5d5b4bc6d497ffa98491e38', '482c811da5d5b4bc6d497ffa98491e38'),
  ('alice',  'alice@failsafe.local',  '8afa847f50a716e64932d995c8e7435a', '8afa847f50a716e64932d995c8e7435a'),
  ('bob',    'bob@failsafe.local',    '0d107d09f5bbe40cade3de5c71e9e9b7', '0d107d09f5bbe40cade3de5c71e9e9b7'),
  ('charlie','charlie@failsafe.local','84d961568a65073a3bcf0eb216b2a576', '84d961568a65073a3bcf0eb216b2a576');

-- Vault items owned by victims
INSERT INTO vault_items (owner_id, title, username, password) VALUES
  (1, 'Company AWS root', 'aws-root', 'aws-Pr0d-K3y!!'),
  (1, 'Internal GitLab',  'admin',    'gitlab-token-9f3a'),
  (2, 'Gmail',            'alice@gmail.com', 'alice-gmail-pw'),
  (2, 'Netflix',          'alice',    'netflixpw'),
  (3, 'Bank login',       'bob123',   'bank-pin-4421'),
  (4, 'Steam',            'charlie',  'steampw');

-- Pre-existing shares with PREDICTABLE / sequential 6-digit codes (FFUF target)
INSERT INTO shares (item_id, share_code, created_by) VALUES
  (1, '100001', 1),
  (2, '100002', 1),
  (5, '100050', 3),
  (6, '100051', 4);
