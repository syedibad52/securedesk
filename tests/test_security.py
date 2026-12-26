import unittest
import sqlite3
from security import account_check, hash_password, verify_password

class SecurityTests(unittest.TestCase):
    def setUp(self):
        self.data = dict(username='student_demo', password='DemoOnly2026!', login_username='student_demo', login_password='DemoOnly2026!')
    def test_valid(self):
        self.assertTrue(account_check(self.data)['authenticated'])
    def test_wrong_password(self):
        self.data['login_password'] = 'WrongDemo2026!'
        self.assertFalse(account_check(self.data)['authenticated'])
    def test_unknown_user(self):
        self.data['login_username'] = 'different_user'
        self.assertFalse(account_check(self.data)['authenticated'])
    def test_invalid_username(self):
        self.data['login_username'] = "name'"
        with self.assertRaises(ValueError): account_check(self.data)
    def test_short_password(self):
        self.data['password'] = 'short'
        with self.assertRaises(ValueError): account_check(self.data)
    def test_oversized(self):
        self.data['password'] = 'a'*129
        with self.assertRaises(ValueError): account_check(self.data)
    def test_wrong_type(self):
        self.data['username'] = 123
        with self.assertRaises(ValueError): account_check(self.data)
    def test_salted_hash(self):
        salt, digest = hash_password('DemoOnly2026!')
        other_salt, other_digest = hash_password('DemoOnly2026!')
        self.assertNotEqual(salt, other_salt)
        self.assertNotEqual(digest, other_digest)
        self.assertTrue(verify_password('DemoOnly2026!', salt, digest))
        self.assertFalse(verify_password('wrong', salt, digest))
    def test_bound_query_literal(self):
        with sqlite3.connect(':memory:') as db:
            db.execute('CREATE TABLE accounts (username TEXT)')
            db.execute('INSERT INTO accounts VALUES (?)', ('student_demo',))
            self.assertIsNone(db.execute('SELECT username FROM accounts WHERE username = ?', ("name'",)).fetchone())

if __name__ == '__main__': unittest.main()
