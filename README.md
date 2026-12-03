\# NIS Application Support Dashboard



A web-based monitoring dashboard developed to support application support and IT operations activities in a local lab environment.



The dashboard provides a centralized view of application health, database connectivity, API availability, and operational monitoring logs.



\## Project Overview



This project demonstrates a basic Application Support monitoring workflow using a React frontend and Flask backend integrated with a MySQL database.



The frontend runs on Windows 11, while the backend and database run on an Ubuntu Server virtual machine.



\## Features



\- \*\*Overview Dashboard\*\* — Displays a summary of monitoring information.

\- \*\*Application Health\*\* — Checks backend application availability.

\- \*\*Database Monitoring\*\* — Checks MySQL database connectivity.

\- \*\*API Monitoring\*\* — Monitors selected application API endpoints and their responses.

\- \*\*Operational Logs\*\* — Displays monitoring activity and recorded events.



\## Technology Stack



| Component | Technology |

|---|---|

| Frontend | React 18, Vite 6 |

| UI | Tailwind CSS, Lucide React |

| Charts | Recharts |

| Backend | Python, Flask |

| Database | MySQL 8.4 |

| Operating System | Windows 11, Ubuntu Server |

| Service Management | systemd |



\## Architecture



The application uses a client-server architecture:



1\. React renders the monitoring dashboard.

2\. Vite proxy forwards API requests to the Ubuntu backend.

3\. Flask processes monitoring requests.

4\. Monitoring checks inspect application health, database connectivity, and API responses.

5\. Monitoring logs are stored in MySQL.

6\. Results are displayed on the dashboard.



See \[System Architecture](docs/architecture.md) for more details.



\## Project Structure



```text

NIS-Application-Support-Dashboard/

├── backend/

├── docs/

│   └── architecture.md

├── evidence/

│   ├── 01-overview.png

│   ├── 02-application-health.png

│   ├── 03-database-monitoring.png

│   ├── 04-api-monitoring.png

│   └── 05-operational-logs.png

├── src/

├── .gitignore

├── index.html

├── package.json

├── package-lock.json

├── README.md

├── README-INTEGRATION.md

└── vite.config.js

```



\## Lab Environment



| Component | Configuration |

|---|---|

| Frontend host | Windows 11 |

| Backend server | Ubuntu Server VM |

| Backend address | `192.168.56.103:5000` |

| Frontend address | `localhost:5174` |

| Database | MySQL 8.4 |

| Backend service | `nis-inventory.service` |



\## Running the Frontend



Install dependencies:



```bash

npm install

```



Start the development server:



```bash

npm run dev

```



Build the frontend:



```bash

npm run build

```



The Vite development server is configured to forward dashboard API requests to the Ubuntu backend. Check `vite.config.js` before running the project in a different environment.



\## Backend Integration



The Flask monitoring module is provided in the `backend/` directory for integration with the existing NIS Inventory backend.



Refer to \[README-INTEGRATION.md](README-INTEGRATION.md) for backend integration instructions.



The backend requires its own Python dependencies, MySQL configuration, and service setup.



\## Security Considerations



\- Existing protected API endpoints retain API key authentication.

\- Backend credentials are kept on the server and should not be committed to source control.

\- Local development configuration is not intended for public production exposure.

\- Production deployment requires additional authentication, access control, HTTPS, and a production-grade WSGI server.



\## Project Scope and Limitations



This project is designed as a local application support monitoring lab.



Monitoring currently covers application health, database connectivity, selected API responses, and operational logs. It does not claim to provide full infrastructure monitoring, CPU/RAM utilization, user activity auditing, or production-grade alerting.



\## Evidence



Screenshots demonstrating the dashboard features are available in the `evidence/` directory.



\## Disclaimer



This project is a learning and portfolio project developed to demonstrate practical application support, troubleshooting, monitoring, and system integration skills.

