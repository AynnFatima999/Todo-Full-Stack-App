---
name: database-skill
description: Create tables, manage migrations, and design database schemas efficiently. Use for backend and data-driven projects.
---

# Database Skill – Tables, Migrations & Schema Design

## Instructions

1. **Schema Design**
   - Identify entities and relationships
   - Normalize data to reduce redundancy
   - Define primary keys, foreign keys, and constraints

2. **Table Creation**
   - Use `CREATE TABLE` statements for structured setup
   - Specify appropriate data types for each column
   - Add indexes for performance on frequently queried columns

3. **Migrations**
   - Create version-controlled migration files
   - Use tools like `Flyway`, `Liquibase`, or ORM migrations (`Prisma`, `Sequelize`, `Alembic`)
   - Apply `up` and `down` scripts for rollbacks

4. **Best Practices**
   - Keep table names singular and consistent
   - Use meaningful column names
   - Document schema with comments
   - Consider data integrity and constraints
   - Optimize for query patterns (indexing, relationships)

5. **Advanced Considerations**
   - Plan for scaling (sharding, partitioning)
   - Use foreign key constraints wisely to maintain integrity
   - Implement soft deletes if needed (`is_deleted` flag)
   - Audit fields: `created_at`, `updated_at`, `deleted_at`

## Example Structure

```sql
-- Create Users table
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  username VARCHAR(50) NOT NULL UNIQUE,
  email VARCHAR(100) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create Posts table with relation to Users
CREATE TABLE posts (
  id SERIAL PRIMARY KEY,
  user_id INT NOT NULL REFERENCES users(id),
  title VARCHAR(150) NOT NULL,
  content TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Example migration
-- Up: Add column
ALTER TABLE posts ADD COLUMN is_published BOOLEAN DEFAULT FALSE;

-- Down: Remove column
ALTER TABLE posts DROP COLUMN is_published;
