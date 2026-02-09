---
name: backend-core
description: Generate backend routes, handle requests/responses, and connect to databases. Use for building server-side APIs and services.
---

# Backend Skill – Routes & DB Handling

## Instructions

1. **Route Setup**
   - Define RESTful endpoints (`GET`, `POST`, `PUT`, `DELETE`)
   - Use clear and consistent route naming
   - Handle route parameters and query strings

2. **Request Handling**
   - Parse incoming requests (JSON, form-data, etc.)
   - Validate input and return proper error messages
   - Implement middleware for authentication, logging, or caching

3. **Response Handling**
   - Send structured JSON responses
   - Include proper HTTP status codes (`200`, `201`, `400`, `404`, `500`)
   - Add helpful messages for success or failure

4. **Database Integration**
   - Connect to relational or NoSQL databases
   - Implement queries, inserts, updates, and deletes
   - Handle DB errors gracefully

5. **Error Handling & Security**
   - Catch exceptions and return informative responses
   - Prevent SQL injection or malicious inputs
   - Use environment variables for secrets (DB credentials, API keys)

## Best Practices
- Keep endpoints single-purpose and predictable
- Maintain consistent JSON response format
- Write modular code (controllers, services, models)
- Use async/await for asynchronous DB operations
- Include logging for debugging and monitoring

## Example Structure (Node.js / Express)
```javascript
import express from "express";
import { connectDB } from "./db.js";
import userRoutes from "./routes/users.js";

const app = express();
app.use(express.json());

// Connect to database
connectDB();

// API routes
app.use("/api/users", userRoutes);

// Global error handler
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ message: "Something went wrong!" });
});

app.listen(3000, () => console.log("Server running on port 3000"));
