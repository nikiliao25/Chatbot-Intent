"""
Conversation Logger
====================
Logs each chatbot exchange (input, response, source, confidence)
to a JSONL file for analysis and debugging.
"""

import json
import os
from datetime import datetime
from pathlib import Path


class ConversationLogger:
    """
    Logs conversations to a JSON Lines file.
    Each line is a JSON object representing one exchange.
    """

    def __init__(self, filepath: str = "logs/conversations.jsonl", enabled: bool = True):
        """
        Args:
            filepath: Path to the log file.
            enabled: If False, logging calls are no-ops.
        """
        self.filepath = filepath
        self.enabled = enabled
        self._session_id = datetime.now().strftime("%Y%m%d_%H%M%S")

        if enabled:
            Path(filepath).parent.mkdir(parents=True, exist_ok=True)

    def log(self, user_input: str, response: str, source: str,
            confidence: float = None, intent_name: str = None) -> None:
        """
        Log a single exchange.

        Args:
            user_input: The user's message.
            response: The bot's response.
            source: Match source ('intent', 'faq', 'fallback').
            confidence: Optional match confidence score.
            intent_name: Optional name of matched intent.
        """
        if not self.enabled:
            return

        entry = {
            "timestamp": datetime.now().isoformat(),
            "session_id": self._session_id,
            "user_input": user_input,
            "response": response,
            "source": source,
            "confidence": confidence,
            "intent_name": intent_name,
        }

        try:
            with open(self.filepath, "a", encoding="utf-8") as f:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        except OSError as e:
            # Don't crash the chatbot if logging fails
            print(f"  Warning: Could not write log entry: {e}")

    def get_session_logs(self) -> list[dict]:
        """Read all log entries for the current session."""
        if not os.path.exists(self.filepath):
            return []

        entries = []
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        entry = json.loads(line)
                        if entry.get("session_id") == self._session_id:
                            entries.append(entry)
        except (OSError, json.JSONDecodeError):
            pass

        return entries

    @property
    def session_count(self) -> int:
        """Return the number of exchanges in the current session."""
        return len(self.get_session_logs())
