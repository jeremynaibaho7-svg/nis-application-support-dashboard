from datetime import datetime, timezone
from flask import Blueprint, jsonify
import mysql.connector
import requests
from config import DB_CONFIG

dashboard_bp = Blueprint("dashboard_monitor", __name__, url_prefix="/dashboard-api")

def db_connection():
    return mysql.connector.connect(**DB_CONFIG, connection_timeout=4)

def ensure_log_table():
    conn = db_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS dashboard_monitoring_logs (
            id BIGINT AUTO_INCREMENT PRIMARY KEY,
            category VARCHAR(40) NOT NULL,
            message VARCHAR(255) NOT NULL,
            status VARCHAR(20) NOT NULL,
            latency_ms INT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cur.close()
    conn.close()

def record(category, message, status, latency_ms=None):
    try:
        ensure_log_table()
        conn = db_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO dashboard_monitoring_logs (category,message,status,latency_ms) VALUES (%s,%s,%s,%s)",
            (category, message, status, latency_ms)
        )
        conn.commit()
        cur.close()
        conn.close()
    except Exception:
        pass

def check_app():
    started = datetime.now(timezone.utc)
    try:
        response = requests.get("http://127.0.0.1:5000/health", timeout=3)
        latency = int((datetime.now(timezone.utc)-started).total_seconds()*1000)
        body = response.json() if response.headers.get("content-type","").startswith("application/json") else {}
        ok = response.status_code == 200 and body.get("status") == "UP"
        return {"status":"UP" if ok else "DOWN","http_status":response.status_code,"latency_ms":latency,
                "application":body.get("application","NIS Inventory Management System")}
    except Exception as exc:
        return {"status":"DOWN","error":str(exc),"latency_ms":None,
                "application":"NIS Inventory Management System"}

@dashboard_bp.get("/health")
def dashboard_health():
    result = check_app()
    record("application","Flask health endpoint",result["status"],result.get("latency_ms"))
    return jsonify(result), 200 if result["status"] == "UP" else 503

@dashboard_bp.get("/database")
def database_status():
    conn = None
    try:
        conn = db_connection()
        cur = conn.cursor()
        cur.execute("SELECT DATABASE()")
        db_name = cur.fetchone()[0]
        tables, total = [], 0
        for table in ("products","inventory"):
            cur.execute("SELECT COUNT(*) FROM `{}`".format(table))
            count = int(cur.fetchone()[0])
            tables.append({"name":table,"records":count,"ok":True})
            total += count
        cur.close()
        record("database","MySQL connection and inventory table checks","UP")
        return jsonify({"status":"UP","database":db_name,"tables":tables,"total_records":total})
    except Exception as exc:
        record("database","MySQL database check","DOWN")
        return jsonify({"status":"DOWN","error":str(exc),"tables":[],"total_records":None}),503
    finally:
        if conn and conn.is_connected():
            conn.close()

@dashboard_bp.get("/api-checks")
def api_checks():
    endpoints = [
        ("/health","Public application health check"),
        ("/products","Protected products endpoint; no API credential is exposed to browser"),
        ("/inventory","Protected inventory endpoint; no API credential is exposed to browser")
    ]
    items = []
    for path, description in endpoints:
        started = datetime.now(timezone.utc)
        try:
            response = requests.get("http://127.0.0.1:5000"+path,timeout=3)
            latency = int((datetime.now(timezone.utc)-started).total_seconds()*1000)
            # 401 is an expected access-control response for protected routes when
            # called without credentials; it does not claim authenticated success.
            ok = response.status_code == 200 if path == "/health" else response.status_code in (200,401)
            items.append({"method":"GET","path":path,"description":description,"ok":ok,
                          "http_status":response.status_code,"latency_ms":latency})
            record("api","GET "+path,"OK" if ok else "DOWN",latency)
        except Exception as exc:
            items.append({"method":"GET","path":path,"description":description,"ok":False,
                          "error":str(exc),"http_status":None,"latency_ms":None})
            record("api","GET "+path,"DOWN")
    return jsonify({"items":items})

@dashboard_bp.get("/logs")
def dashboard_logs():
    try:
        ensure_log_table()
        conn = db_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT id,category,message,status,latency_ms,created_at FROM dashboard_monitoring_logs ORDER BY id DESC LIMIT 100")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        for row in rows:
            if row.get("created_at"):
                row["created_at"] = row["created_at"].isoformat()
        return jsonify({"items":rows})
    except Exception as exc:
        return jsonify({"items":[],"error":str(exc)}),503

@dashboard_bp.get("/overview")
def dashboard_overview():
    app_status = check_app()
    db_response = database_status()
    db_data = db_response.get_json() or {}
    api_data = api_checks().get_json() or {}
    history = []
    try:
        ensure_log_table()
        conn = db_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT DATE_FORMAT(MIN(created_at),'%H:%i') AS label, AVG(latency_ms) AS latency_ms
            FROM dashboard_monitoring_logs
            WHERE category='api' AND latency_ms IS NOT NULL
              AND created_at >= NOW() - INTERVAL 24 HOUR
            GROUP BY DATE_FORMAT(created_at,'%Y-%m-%d %H:%i')
            ORDER BY MIN(created_at) DESC LIMIT 30
        """)
        history = cur.fetchall()
        history.reverse()
        cur.close()
        conn.close()
    except Exception:
        history = []
    return jsonify({
        "checked_at":datetime.now(timezone.utc).isoformat(),
        "services":[{"name":"Flask application","status":app_status.get("status","DOWN")},
                    {"name":"MySQL database","status":db_data.get("status","DOWN")}],
        "history":history
    })
