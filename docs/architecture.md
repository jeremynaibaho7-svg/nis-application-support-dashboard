\# NIS Application Support Dashboard — System Architecture



\## 1. Architecture Overview



The NIS Application Support Dashboard uses a client-server architecture. The React frontend runs on Windows, while the Flask backend and MySQL database run on an Ubuntu Server virtual machine.



The frontend communicates with the backend through a Vite development proxy using the Ubuntu host-only network address.



\## 2. Architecture Diagram



```mermaid

flowchart TB

&#x20;   U\[IT Support / Administrator]



&#x20;   subgraph WIN\["Windows 11 Host"]

&#x20;       UI\["React Dashboard<br/>Vite :5174"]

&#x20;       PROXY\["Vite API Proxy"]

&#x20;   end



&#x20;   subgraph UBUNTU\["Ubuntu Server VM"]

&#x20;       FLASK\["Flask Application<br/>:5000"]

&#x20;       API\["Existing API Routes<br/>/health<br/>/products<br/>/inventory"]

&#x20;       MON\["Monitoring Blueprint<br/>/dashboard-api/\*"]

&#x20;       SERVICE\["systemd<br/>nis-inventory.service"]

&#x20;   end



&#x20;   subgraph DATA\["MySQL 8.4"]

&#x20;       DB\[("nis\_inventory")]

&#x20;       LOG\[("dashboard\_monitoring\_logs")]

&#x20;   end



&#x20;   U --> UI

&#x20;   UI --> PROXY

&#x20;   PROXY -->|"Host-only network"| FLASK

&#x20;   FLASK --> API

&#x20;   FLASK --> MON

&#x20;   SERVICE -.-> FLASK

&#x20;   API --> DB

&#x20;   MON --> DB

&#x20;   MON --> LOG

```



\## 3. Component Description



| Component | Responsibility |

|---|---|

| React Dashboard | Displays monitoring information |

| Vite Proxy | Forwards frontend API requests to Ubuntu |

| Flask Application | Handles backend requests |

| Existing API | Provides inventory application endpoints |

| Monitoring Blueprint | Performs application, database, and API checks |

| MySQL | Stores inventory data and monitoring logs |

| systemd | Manages the backend service lifecycle |



\## 4. Network Configuration



| Component | Address |

|---|---|

| Ubuntu host-only interface | 192.168.56.103 |

| Flask backend | Port 5000 |

| React development server | Port 5174 |

| Frontend API prefix | /dashboard-api |



\## 5. Monitoring Workflow



1\. The dashboard requests monitoring information.

2\. Vite forwards requests to the Flask backend.

3\. Flask executes the monitoring checks.

4\. The monitoring module checks application health, database connectivity, and API responses.

5\. Monitoring results are recorded in MySQL.

6\. The dashboard displays the returned information.



\## 6. Security Considerations



\- Existing protected API endpoints continue to use API key authentication.

\- API credentials remain on the backend and are not embedded in the React frontend.

\- The monitoring dashboard is intended for a controlled local lab environment.

\- Production deployment requires appropriate authentication, access restrictions, and a production WSGI server.



\## 7. Deployment Scope



This architecture represents the local development and monitoring lab environment. The React development server and Vite proxy are not intended to be exposed as a public production deployment.



