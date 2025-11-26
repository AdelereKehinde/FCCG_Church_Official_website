Church Website Project

A full-featured church website built with FastAPI, Vue.js, and PostgreSQL, designed to manage church content, prayer requests, contact messages, ministries, events, giving, and more. This project provides both frontend and backend functionality, offering an interactive, responsive, and modern experience for church members and administrators.



## Screenshots

### 1. Dashboard
![Dashboard](screenshots/screenshot1.PNG)

### 2. Messages Tab
![Payment Tab](screenshots/screenshot2.PNG)

### 3. Prayer Requests
![Giving Tab](screenshots/screenshot3.PNG)

### 4. Events Page
![HomePage](screenshots/screenshot4.PNG)

### 5. Ministries Page
![Map Route](screenshots/screenshot5.PNG)

### 6. Contact Form
![DashBoard](screenshots/screenshot6.PNG)




1. Project Overview

This project is a full church management website, enabling:

Visitors to explore church information, ministries, events, and giving options.

Users to submit prayer requests, contact messages, and inquiries.

Administrators to view, filter, and manage messages, prayer requests, and events.

Secure authentication, read/unread status, and interactive message handling.

Responsive and mobile-friendly frontend with Vue.js components.

The project is scalable, allowing additional modules such as member management, event registration, donation tracking, and newsletter integration.

2. Features
Visitor Features

View church information, ministries, and events.

Submit prayer requests with optional anonymity.

Send contact messages (general inquiries, spiritual counseling, membership, ministry info, events, giving).

Admin Features

CRUD for contact messages, prayer requests, events, and ministries.

Mark messages as read/unread and delete messages.

Filter messages by type and status.

Search messages by name, email, subject, or message content.

Interactive message details with reply form (pending email integration).

Track total messages and unread messages in dashboard.

General Features

Responsive design for desktop, tablet, and mobile devices.

Consistent UI with modern colors, icons, and visual feedback.

Structured frontend components with Vue.js.

Real-time UI updates via fetch and reactive properties.

Full backend API documentation via FastAPI.

3. Technology Stack
Layer	Technology/Library
Backend	FastAPI, SQLAlchemy, PostgreSQL
Frontend	Vue.js 3, HTML, CSS, JavaScript
Database	PostgreSQL
Authentication	JWT, OAuth (Google optional)
Hosting	Localhost / Deployment ready
Styling	CSS (Custom, responsive design)
Utilities	Pydantic models, dotenv, async calls
4. Database Models
PrayerRequest
Column	Type	Description
id	Integer	Primary Key
title	String(255)	Title of prayer request
description	Text	Prayer details
contact_info	JSON	Name, email, phone
prayer_focus	String(255)	Specific focus or topic
status	String(50)	pending/in_progress/answered
is_urgent	Boolean	Mark urgent
is_anonymous	Boolean	Anonymous flag
created_at	DateTime	Creation timestamp
updated_at	DateTime	Last updated timestamp
ContactMessage
Column	Type	Description
id	Integer	Primary Key
name	String(255)	Sender name
email	String(255)	Sender email
phone	String(50)	Optional phone number
subject	String(255)	Message subject
message	Text	Full message content
status	String(50)	unread/read
created_at	DateTime	Timestamp when message submitted

(Other models such as Events, Ministries, Users can be added similarly)

5. API Endpoints
Prayer Requests

POST /api/prayer-requests — Create a prayer request

GET /api/prayer-requests — Fetch all prayer requests

PUT /api/prayer-requests/{id} — Update prayer request

DELETE /api/prayer-requests/{id} — Delete prayer request

Contact Messages

POST /contact/send — Send a contact message

GET /contact/all — Get all contact messages

PUT /contact/read/{id} — Mark a message as read

DELETE /contact/{id} — Delete a message

Events (Optional)

GET /events — Fetch upcoming events

POST /events — Add a new event

(Include more endpoints as needed)

6. Frontend Pages

Dashboard

Shows statistics for total messages, unread messages, prayer requests, and events.

Messages Tab

Displays all contact messages with filters by type, status, and search functionality.

Message preview, details view, mark as read/unread, delete, and reply.

Prayer Requests Tab

Lists all prayer requests, filters by status or urgency, and allows admins to update status.

Events Page

View upcoming events, details, and admin management options.

Ministries Page

Overview of church ministries, descriptions, leaders, and contact info.

Contact/Submission Forms

Frontend forms for visitors to send messages and prayer requests.

7. Screenshots
Dashboard

Messages Tab

Prayer Requests

Events Page

Ministries Page

Contact Form

Installation

Clone the repository:

git clone https://github.com/yourusername/church-website.git
cd church-website


Create virtual environment and install dependencies:

python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt


Set up environment variables:

DATABASE_URL=postgresql://user:password@localhost:5432/churchdb
SECRET_KEY=your_jwt_secret


Run the backend:

uvicorn main:app --reload


Serve the frontend (if using Vue CLI):

npm install
npm run serve

Contributing

Fork the repository

Create your feature branch

Commit your changes

Open a pull request

License

MIT License © 2025