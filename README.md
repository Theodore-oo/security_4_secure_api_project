Architecture diagram
API documentation
Security checklist
Threat model

🔐 Security Improvements (Important)

Add:

1️⃣ Rate Limiting

Prevent brute force login.

Example:

5 login attempts per minute

2️⃣ Input Validation

Limit username length.

min 3
max 30

3️⃣ HTTPS Only

Never expose API on HTTP in production.

4️⃣ Logging

Log:

login attempts

failed authentication

suspicious activity

5️⃣ Use Environment Variables

Never hardcode secrets.

Bad:

SECRET = "supersecret"

Better:

SECRET = os.getenv("SECRET_KEY")

🧪 Security Testing

Test API with:

Burp Suite

OWASP ZAP

Test for:

SQL injection

broken auth

brute force

IDOR