# NIS Application Support Dashboard

Drop this `05-Dashboard` folder into the existing NIS Inventory Management System project root.

## Existing backend expected
- Flask app: `01-Source-Code/app.py`
- `config.py` contains `DB_CONFIG`
- MySQL database: `nis_inventory`
- Tables: `products`, `inventory`
- Existing endpoints: `/health`, `/products`, `/inventory`
- Flask port: `5000`

## Frontend setup
From PowerShell inside `05-Dashboard`:
```powershell
npm install
npm run dev
```
Open `http://localhost:5173`.

## Connect the Flask backend
1. Copy `backend/dashboard_monitor.py` to `01-Source-Code/dashboard_monitor.py`.
2. In existing `app.py`, after creating `app = Flask(__name__)`, add:
```python
from dashboard_monitor import dashboard_bp
app.register_blueprint(dashboard_bp)
```
3. Ensure `requests` and `mysql-connector-python` are installed in the existing Python environment:
```powershell
pip install requests mysql-connector-python
```
4. Restart Flask.

The blueprint imports `DB_CONFIG` from the existing `config.py`. It does not expose the API key to React and does not replace existing routes or inventory tables.

## Honest monitoring scope
- Flask health status is read from the real `/health` endpoint.
- MySQL connection, table checks, and row counts are queried live.
- API endpoint latency is measured when the dashboard checks each endpoint.
- Monitoring events are stored in a new `dashboard_monitoring_logs` table, created automatically.
- Existing protected `/products` and `/inventory` endpoints are checked without sending credentials; HTTP 401 means the route is present and protected, not a successful authenticated data read.
- User activity is not displayed because the existing app has no connected login/audit-event source.
- CPU, RAM, and process uptime are omitted until the backend exposes real measurements.
- Keep this lab dashboard on the isolated/local environment. Add authentication and access controls before exposing it to an untrusted network.
