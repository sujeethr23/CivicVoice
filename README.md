\# 🎙️ CivicVoice – Voice-First Public Grievance Assistant



\*\*Your Voice. Your Community. Your Change.\*\*



CivicVoice is a voice-first public grievance assistant that helps citizens report everyday civic problems using voice or text. It automatically categorizes complaints, generates unique complaint IDs, and provides complaint tracking through a simple web interface.



\## 🚀 Problem Statement



Citizens often face difficulties reporting local civic issues such as garbage accumulation, damaged roads, water leakage, drainage problems, and electricity issues.



CivicVoice provides a simple digital platform to make complaint registration and tracking easier.



\## 💡 Solution



CivicVoice allows citizens to:

\- Submit complaints using voice or text.

\- Automatically categorize reported issues.

\- Receive a unique complaint ID.

\- Track complaint status.

\- View complaint details.



An admin dashboard provides a centralized view of complaints and allows status updates.



✨ Key Features



1\. \*\*Voice-Based Complaint Registration\*\* – Report civic issues using browser speech recognition.

2\. \*\*Text-Based Complaint Registration\*\* – Submit complaints by typing.

3\. \*\*Automatic Categorization\*\* – Classifies complaints into Garbage, Water, Road, Drainage, Electricity, and Other.

4\. \*\*Unique Complaint ID\*\* – Generates a unique ID for every complaint.

5\. \*\*Complaint Tracking\*\* – Citizens can check their complaint details using the ID.

6\. \*\*Admin Dashboard\*\* – View complaints, search records, filter categories, and update statuses.

7\. \*\*Live Dashboard Updates\*\* – Automatically refreshes complaint information.

8\. \*\*Persistent Database\*\* – Stores complaints using SQLite and a Docker volume.



🛠️ Technology Stack



\- \*\*Frontend:\*\* HTML, CSS, JavaScript

\- \*\*Backend:\*\* Python, Flask

\- \*\*Database:\*\* SQLite

\- \*\*Voice Recognition:\*\* Browser Speech Recognition API

\- \*\*Containerization:\*\* Docker and Docker Compose



📁Project Structure



```text

CivicVoice/

├── app.py

├── requirements.txt

├── Dockerfile

├── docker-compose.yml

├── .dockerignore

├── .gitignore

├── .env.example

└── templates/

&#x20;   ├── index.html

&#x20;   ├── dashboard.html

&#x20;   └── track.html

```



⚙️ Run Using Docker



Prerequisites

\- Docker Desktop

\- Docker Compose



Installation



Clone the repository:



```bash

git clone https://github.com/sujeethr23/CivicVoice.git

```



Navigate into the project:



```bash

cd CivicVoice

```



Build and start the application:



```bash

docker compose up --build

```



Open the application:



\*\*http://localhost:5000\*\*



Available Pages



\- Homepage: `http://localhost:5000`

\- Complaint Tracking: `http://localhost:5000/track`

\- Admin Dashboard: `http://localhost:5000/dashboard`



To stop the application:



```bash

docker compose down

```



The named Docker volume preserves complaint data across container restarts. Do not use `docker compose down -v` if you want to preserve that volume.



🌍 Expected Impact



CivicVoice aims to make civic complaint reporting more accessible and convenient, particularly for citizens who prefer speaking rather than typing.



It can help communities organize local complaints and make their progress easier to monitor.



A future pilot could evaluate complaint registration time, successful tracking, and the time taken to update complaint statuses.



🔮 Future Enhancements



\- Regional language voice support.

\- Location-based complaint reporting.

\- Integration with authorized municipal complaint systems.

\- Notifications for complaint status changes.

\- Improved complaint classification.



⚠️ Current Limitations



\- Complaint classification currently uses keyword-based rules.

\- Voice recognition depends on browser support and permissions.

\- The current version is a prototype and is not connected to official government grievance systems.

\- The admin dashboard is a prototype and does not yet implement production-grade authentication.



👨‍💻 Developer



\*\*Sujeeth R\*\*



GitHub: https://github.com/sujeethr23



📜 Project



\*\*CivicVoice – Voice-First Public Grievance Assistant\*\*



Built for a civic innovation hackathon.

