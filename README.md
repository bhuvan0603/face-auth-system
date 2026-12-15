# AI Face Authentication System

A full-stack face authentication application that uses facial recognition to register users and verify their identity through a webcam.

The project combines a React frontend with a FastAPI backend. Users can capture their face through the browser, register their facial encoding, and log in using a new camera capture. Successful authentication returns a JWT access token that can be used to access a protected API endpoint.

## Live Demo

- **Frontend:** https://face-auth-frontend-wine.vercel.app/
- **Backend API:** https://face-auth-system-oezu.onrender.com/

## Application Screenshots

### Face Registration

The application captures a webcam image and registers the user's facial encoding.

![Successful face registration](docs/screenshots/registration-success.png)

### Registration Confirmation

![Registration successful](docs/screenshots/registration-alert.png)

### Login Confirmation

The application confirms successful face authentication.

![Login successful](docs/screenshots/login-success-alert.png)

## Project Overview

The application provides a simple face-based authentication workflow:

1. A user enters their name and captures an image using the webcam.
2. The frontend sends the captured image to the backend.
3. During registration, the backend extracts a facial encoding and stores it in the database.
4. During login, the backend extracts a new facial encoding and compares it with registered users.
5. If a matching face is found, the backend generates a JWT access token.
6. The frontend uses that token to request access to a protected endpoint.

The backend stores facial encodings rather than the original uploaded face photographs.

## Features

- Webcam-based image capture.
- Face registration using a user's name.
- Facial encoding extraction and comparison.
- Face-based login.
- JWT token generation and validation.
- Protected API endpoint.
- SQLite database with SQLAlchemy.
- React frontend connected to a FastAPI backend.
- Deployed frontend and backend.

## Technology Stack

### Frontend
- React
- JavaScript
- Axios
- React Webcam
- Framer Motion
- React Icons
- React Hot Toast

### Backend
- Python 3.10
- FastAPI
- Uvicorn
- face-recognition
- dlib
- NumPy
- Pillow
- SQLAlchemy
- SQLite
- PyJWT
- python-dotenv

### Deployment
- Vercel — frontend hosting
- Render — backend hosting

## Project Structure

```text
faceauthsystem/
│
├── face-auth-frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   └── Camera.js
│   │   ├── api.js
│   │   └── App.js
│   ├── package.json
│   └── README.md
│
├── face-auth-system/
│   ├── app/
│   │   ├── auth/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── db.py
│   │   ├── main.py
│   │   └── ...
│   ├── requirements.txt
│   └── .python-version
│
└── .gitignore
```

## Getting Started

Follow these instructions to run the application locally.

### Prerequisites

- Python 3.10
- Node.js and npm
- Git

### 1. Clone the repository

```powershell
git clone https://github.com/bhuvan0603/face-auth-system.git
cd face-auth-system
```

### 2. Backend Setup

Open a terminal in the backend directory:

```powershell
cd face-auth-system
```

Create and activate a Python virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
pip install -r requirements.txt
```

Create a `.env` file in the backend directory with the following configuration:

```env
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

Replace `your_secret_key` with a securely generated secret. Do not commit your `.env` file.

Start the backend:

```powershell
uvicorn app.main:app --reload
```

The backend will be available at:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

### 3. Frontend Setup

Open another terminal at the repository root:

```powershell
cd face-auth-frontend
```

Install frontend dependencies:

```powershell
npm install
```

Start the React application:

```powershell
npm start
```

The frontend will be available at:

http://localhost:3000

Allow browser camera access when prompted.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend health message |
| POST | `/face/register` | Register a user using a face image |
| POST | `/face/login` | Authenticate using a face image |
| GET | `/protected` | Access a JWT-protected endpoint |

### Registration

`POST /face/register?name={username}`

Accepts a username and an image uploaded as a multipart form file.

The backend extracts the face encoding and stores it for future comparison.

### Login

`POST /face/login`

Accepts a face image as a multipart form file.

When a registered face matches, the backend returns an access token.

### Protected Route

`GET /protected`

Requires a valid JWT bearer token in the authorization header.

## Database

The backend uses SQLite with SQLAlchemy.

The user table stores:

- User ID
- Username
- Facial encoding

The database is initialized when the FastAPI application starts.

## Authentication Details

The application uses JSON Web Tokens (JWT) for protected API access.

After successful face verification:

- The backend creates a JWT containing the authenticated username.
- The frontend stores the returned access token in browser local storage.
- The frontend sends the token in the `Authorization: Bearer` header when requesting the protected endpoint.
- The backend validates the token before granting access.

## Important Security Considerations

This project is a learning and portfolio prototype, not a production-ready biometric authentication system.

- Facial encodings are biometric data and should be handled securely.
- The current implementation does not include liveness detection or anti-spoofing protection.
- Face matching uses a configured tolerance value and should not be treated as proof of identity.
- Additional security controls, monitoring, and privacy safeguards would be required before real-world deployment.
- Keep secret keys and environment variables out of source control.

## Future Improvements

Potential improvements include:

- Liveness detection and anti-spoofing.
- Stronger biometric data protection.
- Improved user management.
- Better authentication and session management.
- Automated backend and frontend tests.
- Enhanced error handling and user feedback.

## Author

Developed as a full-stack AI and backend engineering portfolio project.

**GitHub:** https://github.com/bhuvan0603/face-auth-system

**Live Application:** https://face-auth-frontend-wine.vercel.app/