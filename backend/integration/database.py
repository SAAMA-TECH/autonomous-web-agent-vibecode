import json
import logging
import sqlite3
from typing import Any, Dict, List, Optional
from shared.schemas import BrowserResult, GoalSchema, PlanStep


logger = logging.getLogger(__name__)


class SessionDatabase:
    """SQLite session cache and task state management for agent runs."""

    def __init__(self, db_path: str = "session_cache.db") -> None:
        self.db_path = db_path
        self._init_db()

    def _init_db(self) -> None:
        """Initializes database schema tables."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS sessions (
                    goal_id TEXT PRIMARY KEY,
                    objective TEXT NOT NULL,
                    constraints TEXT,
                    metadata TEXT,
                    status TEXT DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS plan_steps (
                    step_pk INTEGER PRIMARY KEY AUTOINCREMENT,
                    goal_id TEXT NOT NULL,
                    step_id INTEGER NOT NULL,
                    action TEXT NOT NULL,
                    url TEXT,
                    selector TEXT,
                    input_value TEXT,
                    description TEXT,
                    status TEXT DEFAULT 'pending',
                    FOREIGN KEY(goal_id) REFERENCES sessions(goal_id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS browser_results (
                    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    goal_id TEXT NOT NULL,
                    step_id INTEGER NOT NULL,
                    status TEXT NOT NULL,
                    final_url TEXT,
                    raw_html TEXT,
                    screenshot_path TEXT,
                    error_message TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY(goal_id) REFERENCES sessions(goal_id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS final_reports (
                    report_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    goal_id TEXT UNIQUE NOT NULL,
                    report_json TEXT NOT NULL,
                    confidence_score REAL NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY(goal_id) REFERENCES sessions(goal_id)
                )
            """)
            conn.commit()

    def create_session(self, goal: GoalSchema, steps: List[PlanStep]) -> None:
        """Saves a new goal session and its initial execution steps."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO sessions (goal_id, objective, constraints, metadata, status) VALUES (?, ?, ?, ?, ?)",
                (
                    goal.goal_id,
                    goal.objective,
                    json.dumps(goal.constraints),
                    json.dumps(goal.metadata),
                    "initialized",
                ),
            )
            for s in steps:
                cursor.execute(
                    "INSERT INTO plan_steps (goal_id, step_id, action, url, selector, input_value, description) VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (
                        goal.goal_id,
                        s.step_id,
                        s.action.value,
                        s.url,
                        s.selector,
                        s.input_value,
                        s.description,
                    ),
                )
            conn.commit()

    def update_session_status(self, goal_id: str, status: str) -> None:
        """Updates the status of a session run."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE sessions SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE goal_id = ?",
                (status, goal_id),
            )
            conn.commit()

    def save_browser_result(self, goal_id: str, result: BrowserResult) -> None:
        """Stores a raw browser step execution result."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO browser_results (goal_id, step_id, status, final_url, raw_html, screenshot_path, error_message) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    goal_id,
                    result.step_id,
                    result.status,
                    result.final_url,
                    result.raw_html,
                    result.screenshot_path,
                    result.error_message,
                ),
            )
            conn.commit()

    def save_final_report(self, goal_id: str, report_json: str, confidence_score: float) -> None:
        """Stores the synthesized final report deliverable."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT OR REPLACE INTO final_reports (goal_id, report_json, confidence_score) VALUES (?, ?, ?)",
                (goal_id, report_json, confidence_score),
            )
            cursor.execute(
                "UPDATE sessions SET status = 'completed', updated_at = CURRENT_TIMESTAMP WHERE goal_id = ?",
                (goal_id,),
            )
            conn.commit()

    def get_session(self, goal_id: str) -> Optional[Dict[str, Any]]:
        """Retrieves complete session history and outcomes for a goal_id."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM sessions WHERE goal_id = ?", (goal_id,))
            session = cursor.fetchone()
            if not session:
                return None

            cursor.execute("SELECT * FROM plan_steps WHERE goal_id = ? ORDER BY step_id ASC", (goal_id,))
            steps = [dict(row) for row in cursor.fetchall()]

            cursor.execute("SELECT * FROM final_reports WHERE goal_id = ?", (goal_id,))
            report = cursor.fetchone()

            return {
                "session": dict(session),
                "steps": steps,
                "report": json.loads(report["report_json"]) if report else None,
            }

    def list_sessions(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Lists recent agent execution sessions."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM sessions ORDER BY created_at DESC LIMIT ?", (limit,))
            return [dict(row) for row in cursor.fetchall()]
