"""Core security operations. All records are temporary, fictional and request-local."""
import hashlib
import hmac
import re
import secrets
import sqlite3
from contextlib import closing

ITERATIONS = 600_000
USERNAME = re.compile(r'[A-Za-z][A-Za-z0-9_]{2,19}\Z')


def hash_password(password, salt=None):
    """Derive a salted password verifier; never store the plaintext."""
    salt = secrets.token_bytes(16) if salt is None else salt
    digest = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, ITERATIONS)
    return salt, digest


def verify_password(password, salt, expected):
    return hmac.compare_digest(hash_password(password, salt)[1], expected)


def account_check(data):
    """Register a fictional account and verify a login in one isolated lab run."""
    if not isinstance(data, dict):
        raise ValueError('Expected a JSON object.')
    fields = ('username', 'password', 'login_username', 'login_password')
    if any(not isinstance(data.get(field), str) for field in fields):
        raise ValueError('All four fields must be text.')
    username, password, login_username, login_password = (data[field] for field in fields)
    if not USERNAME.fullmatch(username):
        raise ValueError('Registration username: 3–20 letters, numbers or underscores; start with a letter.')
    if not 12 <= len(password) <= 128:
        raise ValueError('Registration password must contain 12–128 characters.')
    if not USERNAME.fullmatch(login_username):
        raise ValueError('Login username rejected by input validation.')
    if not 1 <= len(login_password) <= 128:
        raise ValueError('Login password must contain 1–128 characters.')
    salt, digest = hash_password(password)
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('CREATE TABLE accounts (username TEXT PRIMARY KEY, salt BLOB NOT NULL, digest BLOB NOT NULL)')
        db.execute('INSERT INTO accounts VALUES (?, ?, ?)', (username, salt, digest))
        row = db.execute('SELECT salt, digest FROM accounts WHERE username = ?', (login_username,)).fetchone()
        # Always perform a password check, including for an unknown account.
        verifier = row if row else (salt, digest)
        matches = verify_password(login_password, *verifier)
        authenticated = row is not None and matches
    return {'authenticated': authenticated, 'message': 'Demo login accepted.' if authenticated else 'Invalid username or password.',
            'checks': ['Server-side validation passed', 'Random salt and PBKDF2-SHA256 password verifier created', 'Parameterized SQLite query executed', 'Temporary database closed; no account retained']}
