# Pastebin
🚀Microservice Pastebin clone for FastAPI, SQLAlchemy and PostgreSQL


## Features
- Registration and authorization of users (JWT, FastAPI Users)
- Creation and storage of posts (PostgreSQL + SQLAlchemy)
- Generation of unique short links (Redis + Base64)
- File storage in MinIO (S3-compatible storage)


## 🛠 Tech Stack
- **Backend:** Python, FastAPI
- **Database:** PostgreSQL, SQLAlchemy
- **Cache & Queue:** Redis
- **Storage:** MinIO (S3)
- **Auth:** FastAPI Users
- **Architecture:** Microservices (Docker + Docker Compose)


## Architecture
<img width="738" height="454" alt="pastebin_architecture_final" src="https://github.com/user-attachments/assets/632cf223-cc7d-43b1-8689-da239bf90335" />


## 🚀 Installation & Run
1. Clone repository:
   ```bash
   git clone https://github.com/Nuclear60mb/Pastebin.git
   cd Pastebin
   docker-compose up --build


## Usage
1. Register
   ```bash
   curl -X POST http://localhost:8001/users/register \
    -H "Content-Type: application/json" \
    -d '{
      "username": "some_username",
      "gender": "male",
      "email": "test@example.com",
      "password": "strongpassword",
      }'

  2. Authorization
     ```bash
     curl -X POST http://localhost:8001/auth/jwt/login \
      -H "Content-Type: application/x-www-form-urlencoded" \
      -d '{
         "username=test@example.com&password=strongpassword"
      }'

  3. Creating a post
     ```bash
     curl -X POST http://localhost:8002/posts/ \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer <JWT_TOKEN>" \
      -d '{
        "title": "My first paste",
        "content": "Hello, Pastebin!"
      }'

4. Getting a post
   ```bash
   curl -X GET http://localhost:8002/posts/<HASH> \
      -H "Authorization: Bearer <JWT_TOKEN>"


  ## 📚 API Documentation
- Users Service: [http://localhost:8001/docs](http://localhost:8001/docs)
- Posts Service: [http://localhost:8002/docs](http://localhost:8002/docs)
- Hash Service: [http://localhost:8003/docs](http://localhost:8003/docs)
- Storage Service: [http://localhost:8004/docs](http://localhost:8004/docs)


## 🛠 Roadmap / TODO
⏳ Cover services with unit and integration tests

⏳ Implement caching of popular posts with Redis

⏳ Add temporary links for posts (e.g. expire after 24h)

⏳ Add temporary posts (self-destruct after expiration)

⏳ Build a minimal frontend to interact with the services (React or simple HTML/CSS/JS)


## 👨‍💻 Author
- [Github](https://github.com/Nuclear60mb)
- [LinkedIn](https://www.linkedin.com/in/alexander-botko/)


## License
This project is licensed under the MIT License. See the [LICENSE](https://github.com/Nuclear60mb/Pastebin/blob/main/LICENSE) file for details.
