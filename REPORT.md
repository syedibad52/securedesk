# SecureDesk — AI Ethics, Security Considerations and Professional Best Practices
## SecureDesk: Student Account Security Lab
Student name: __________  USN: __________  Section: __________

### 1. Aim and objective
Develop an AI-assisted student account demonstration, identify security issues, correct them and analyze ethical risks. The application is a request-local demonstration: registration and login run together and the database is destroyed afterwards.

### 2. Technology and workflow
Python, SQLite, HTML, CSS, JavaScript; Flask adapter for hosting and a dependency-free local server. The interface accepts fictional account details, sends JSON to the backend, validates the fields, creates a salted password verifier, inserts the demo user into SQLite, queries by username using bound parameters and verifies the submitted login password. The database closes at the end of the request. No persistent account is created.

### 3. AI assistance and prompts
The project was generated with ChatGPT in response to the assignment. The following are suggested reproducible prompts, not a transcript of prompts already submitted. Run them independently and screenshot the real responses:
1. Generate a simple Python and SQLite student login example for a local classroom exercise, using fictional data. Explain any security assumptions.
2. Audit this code for hardcoded credentials, weak validation, plaintext password storage and unsafe SQL construction. Explain risk and impact.
3. Refactor the code using server-side validation, salted password hashing, parameterized queries and clear error handling. Remove unnecessary privileged credentials.
4. Organize the app into modules, add documentation and automated tests, and explain limitations and privacy protections.

### 4. Ethical analysis of AI-generated code
AI can speed up development but may produce insecure, outdated or incorrect code. The developer is accountable for reviewing and testing generated suggestions. Do not send confidential code, real credentials or student data to AI tools without authorization. Disclose AI assistance, check third-party licenses and avoid presenting generated work as independently written. Generated examples may not cover all attack scenarios.

### 5. Vulnerability analysis and corrections
| Issue | Risk | Correction |
|---|---|---|
| Hardcoded privileged password | Source leaks expose access | Remove the privileged account; use environment variables or a secret manager for real deployment secrets. Public form presets are fictional, not privileged credentials. |
| Improper input validation | Unexpected or oversized fields break application assumptions | Validate types, username format and length, password length and request size server-side. |
| Plaintext storage | Storage compromise exposes passwords | Store a per-account random salt and PBKDF2-HMAC-SHA256 verifier (600,000 iterations) in the temporary database; use constant-time comparison. |
| SQL injection | Concatenated input can alter SQL meaning | Use SQLite placeholders and bound values; additionally reject invalid usernames. |

Before version: see examples/insecure_reference.py.txt. This is an illustrative non-executed snippet, not a deployed vulnerable application. After version: see security.py. For example, `db.execute('SELECT salt, digest FROM accounts WHERE username = ?', (login_username,))` keeps input separate from SQL syntax. Hashing is one-way password verification, not encryption.

### 6. Professional coding practices
Separation of concerns: HTTP adapter, security logic, UI and tests are independent. Meaningful names, docstrings and bounded inputs improve readability. Generic authentication failures avoid revealing account existence. The UI renders output using textContent instead of injecting HTML. Errors are handled without exposing database internals. The local server binds only to localhost. No account data is retained.

### 7. Case study: ChatGPT privacy incident (20 March 2023)
OpenAI reported on 24 March 2023 that a bug in an open-source library allowed some active users to see titles of other users’ conversations. Limited payment-related information could also have been visible for 1.2% of Plus subscribers active during a specific nine-hour window. This was a software and data isolation issue, not a claim that a language model intentionally leaked data. The ethical concerns include confidentiality, informed trust, accountability and the need for timely disclosure. The incident demonstrates why developers should test isolation, review dependencies, minimize data retention and have a response process. SecureDesk illustrates isolation using a new in-memory database per request.
Source: OpenAI, March 20 ChatGPT outage: Here’s what happened, 24 March 2023. https://openai.com/index/march-20-chatgpt-outage/

### 8. Testing and evidence
The attached test-results.txt and http-test-results.txt contain executed test results. Four interactive cases: matching credentials accepted, wrong password denied, invalid username rejected, short registration password rejected. Automated tests additionally cover unknown accounts, oversized inputs, incorrect types, salt uniqueness, verifier behavior and SQL parameter binding. Flask hosting and browser execution were not verified in the authoring environment. Local HTTP and core tests passed.

Insert your own screenshots after independently running the application:
- AI prompts and AI-generated code response.
- Dashboard and valid login output.
- Wrong password, invalid input and short password outputs.
- Vulnerable and corrected source code.
- Terminal automated test output.
- Deployed public URL and final test, if hosted.

### 9. Conclusion
AI-assisted development can save time, but the output needs human review, testing, secure coding practices and responsible data handling. Input validation, safe SQL queries, salted password verification and data minimization help reduce common risks. This limited educational demo does not replace a fully hardened production authentication system.

### Viva questions
1. Why use parameterized queries? They keep user data separate from SQL commands.
2. Why hash passwords? To verify passwords without storing plaintext.
3. What is a salt? Random data added to a password before hashing so equal passwords yield different verifiers.
4. How is a real secret managed? Use an environment variable or managed secret store, never commit it to Git.
5. Why is responsible AI use important? AI can generate errors; human review and privacy protection remain necessary.
