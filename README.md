## Project Requirements

### User Authentication Backend

1. Database
- Create a PostgreSQL database.
- Create a 'Users' table.
- Include a Primary Key and a unique email field.


2. FastAPI
- Set up a FastAPI application.
- Connect to PostgreSQL.
- Use SQLAlchemy ORM.


3. User Registration
- POST /auth/register
- Accept user name, email, and password.
- Hash the password.
- Prevent duplicate emails.


4. User Login
- POST /auth/login
- Verify the email and password.
- Generate a JWT access token.


5. Protected API
- GET /users/me
- Validate the JWT token.
- Return information for the current user.


6. Docker
- Create a Dockerfile.
- Create a Docker Compose file.
- Run the PostgreSQL container.
- Run the FastAPI container.


7. Pytest
- Registration tests
- Login tests
- JWT tests
- Protected route tests
- Invalid input tests



