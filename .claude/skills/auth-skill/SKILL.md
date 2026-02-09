---
name: auth-skill
description: Implement secure authentication systems including signup, signin, password hashing, JWT-based auth, and Better Auth integration.
---

# Authentication Skill

## Instructions

1. **User Registration (Signup)**
   - Validate input (email, password strength)
   - Hash passwords before storage
   - Prevent duplicate accounts
   - Store minimal required user data

2. **User Login (Signin)**
   - Verify credentials securely
   - Compare hashed passwords
   - Handle invalid attempts gracefully
   - Return auth tokens on success

3. **Password Security**
   - Use industry-standard hashing (bcrypt / argon2)
   - Apply proper salt rounds
   - Never store plain-text passwords

4. **JWT Authentication**
   - Generate access tokens on login
   - Sign tokens with a secure secret
   - Set expiration and refresh strategy
   - Protect private routes using middleware

5. **Better Auth Integration**
   - Configure Better Auth provider
   - Enable session and token management
   - Integrate OAuth or credentials-based auth
   - Handle callbacks and user persistence

## Best Practices
- Enforce strong password policies
- Use HTTPS only
- Store secrets in environment variables
- Implement token expiration & refresh
- Rate-limit auth endpoints
- Follow least-privilege access control

## Example Structure
```ts
// Signup
const hashedPassword = await bcrypt.hash(password, 12);

// Signin
const isValid = await bcrypt.compare(password, user.password);

// JWT
const token = jwt.sign(
  { userId: user.id, email: user.email },
  process.env.JWT_SECRET,
  { expiresIn: "1h" }
);

// Protected Route Middleware
export const authMiddleware = (req, res, next) => {
  const token = req.headers.authorization?.split(" ")[1];
  const decoded = jwt.verify(token, process.env.JWT_SECRET);
  req.user = decoded;
  next();
};
