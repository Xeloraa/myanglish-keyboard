#!/usr/bin/env python3
"""Local collection server. Does not import or call the production engine."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.launch_gate import LaunchBlocked, assert_production_launch  # noqa: E402
from myanglishnorm.collection_schema import (  # noqa: E402
    CollectionError,
    ConsentState,
    OptionalMetadata,
    collection_record_from_dict,
    metadata_from_dict,
)
from myanglishnorm.dashboard import stats_to_public_dict, summarize  # noqa: E402
from myanglishnorm.ids import (  # noqa: E402
    PARTICIPANT_RE,
    IdError,
    new_participant_id,
    new_record_id,
    new_session_id,
    require_match,
)
from myanglishnorm.pii import PiiError  # noqa: E402
from myanglishnorm.store import CollectionStore, ImmutabilityError  # noqa: E402
from myanglishnorm.tasks import assign_tasks, load_task_bank  # noqa: E402

STATIC = HERE / "static"
TASK_BANK = HERE / "tasks" / "task_bank.json"
VAR = HERE / "var"
MAX_BODY = 32_768


def _load_config() -> dict[str, Any]:
    base = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
    local = HERE / "config.local.json"
    if local.exists():
        base.update(json.loads(local.read_text(encoding="utf-8")))
    return base


class CollectionApp:
    def __init__(
        self,
        config: dict[str, Any],
        *,
        store_path: Path | None = None,
        task_bank: Path | None = None,
    ) -> None:
        self.config = config
        self.mode = str(config.get("mode", "development"))
        if self.mode not in {"development", "staging", "production"}:
            raise CollectionError(f"invalid mode: {self.mode}")
        if self.mode == "production":
            assert_production_launch(config)
        self.tasks = load_task_bank(task_bank or TASK_BANK)
        self.tasks_by_id = {task.task_id: task for task in self.tasks}
        path = store_path or (VAR / self.mode / "submissions.jsonl")
        self.store = CollectionStore(path)
        self.sessions: dict[str, dict[str, Any]] = {}

    def public_config(self) -> dict[str, Any]:
        return {
            "mode": self.mode,
            "minimum_participant_age": int(self.config.get("minimum_participant_age", 18)),
            "approximate_duration": self.config.get("approximate_duration"),
            "researcher_name": self.config.get("researcher_name"),
            "researcher_email": self.config.get("researcher_email"),
            "institution": self.config.get("institution"),
            "engine_used": False,
        }

    def start_session(self, payload: dict[str, Any]) -> dict[str, Any]:
        requested = str(payload.get("participant_id") or "").strip()
        if requested:
            participant_id = require_match(requested, PARTICIPANT_RE, "participant_id")
        else:
            participant_id = new_participant_id()
        session_id = new_session_id()
        counts = self.config.get("session_task_counts") or {}
        assigned = assign_tasks(
            self.tasks,
            prompted_n=int(counts.get("prompted_natural_typing", 8)),
            free_n=int(counts.get("free_natural_input", 4)),
            seed=int.from_bytes(session_id.encode(), "little") % 10_000_000,
        )
        self.sessions[session_id] = {
            "participant_id": participant_id,
            "consent": None,
            "metadata": OptionalMetadata(),
            "assigned": [task.task_id for task in assigned],
            "submitted": [],
        }
        return {
            "session_id": session_id,
            "participant_id": participant_id,
            "task_count": len(assigned),
        }

    def save_consent(self, payload: dict[str, Any]) -> dict[str, Any]:
        session = self._session(payload)
        consent = ConsentState(
            participation=bool(payload.get("participation")),
            research_use=bool(payload.get("research_use")),
            public_release=bool(payload.get("public_release")),
            publication_examples=bool(payload.get("publication_examples")),
            age_attested=bool(payload.get("age_attested")),
            minimum_age_policy=int(self.config.get("minimum_participant_age", 18)),
        )
        consent.validate()
        session["consent"] = consent
        session["metadata"] = metadata_from_dict(payload.get("metadata") or {})
        return {"ok": True, "tasks": [self.tasks_by_id[tid].public_dict() for tid in session["assigned"]]}

    def submit(self, payload: dict[str, Any]) -> dict[str, Any]:
        session = self._session(payload)
        consent = session.get("consent")
        if not isinstance(consent, ConsentState):
            raise CollectionError("consent is required before submissions")
        task_id = str(payload.get("task_id", ""))
        if task_id not in session["assigned"]:
            raise CollectionError("task is not assigned to this session")
        if task_id in session["submitted"]:
            raise CollectionError("duplicate task submission")
        task = self.tasks_by_id[task_id]
        raw_text = payload.get("raw_myanglish")
        if not isinstance(raw_text, str) or not raw_text.strip():
            raise CollectionError("empty response")
        intended = payload.get("intended_burmese") or []
        if isinstance(intended, str):
            intended = [line.strip() for line in intended.splitlines() if line.strip()]
        record = collection_record_from_dict(
            {
                "collection_schema_version": "1.0.0",
                "id": new_record_id(),
                "participant_id": session["participant_id"],
                "session_id": payload["session_id"],
                "task_id": task.task_id,
                "task_type": task.task_type,
                "raw_myanglish": raw_text,
                "intended_burmese": intended,
                "target_burmese": task.target_burmese,
                "scenario": task.scenario_en,
                "category": task.category,
                "origin": "human" if self.mode == "production" else "test_only",
                "source": "collection_app",
                "collection_batch": str(self.config.get("collection_batch", "b_unconfigured")),
                "environment": self.mode,
                "annotation_status": "unannotated",
                "self_confidence": payload.get("self_confidence", ""),
                "would_type_differently": bool(payload.get("would_type_differently")),
                "alternate_self_report": str(payload.get("alternate_self_report", "")),
                "consent": {
                    "participation": consent.participation,
                    "research_use": consent.research_use,
                    "public_release": consent.public_release,
                    "publication_examples": consent.publication_examples,
                    "age_attested": consent.age_attested,
                    "minimum_age_policy": consent.minimum_age_policy,
                },
                "metadata": {
                    "age_range": session["metadata"].age_range,
                    "region_broad": session["metadata"].region_broad,
                    "primary_language": session["metadata"].primary_language,
                    "burmese_proficiency": session["metadata"].burmese_proficiency,
                    "uses_myanglish_regularly": session["metadata"].uses_myanglish_regularly,
                    "myanglish_frequency": session["metadata"].myanglish_frequency,
                    "typing_platform": session["metadata"].typing_platform,
                },
                "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            }
        )
        self.store.append_record(record)
        session["submitted"].append(task_id)
        remaining = [tid for tid in session["assigned"] if tid not in session["submitted"]]
        return {"ok": True, "remaining": len(remaining)}

    def stats(self) -> dict[str, Any]:
        records = self.store.records() if self.store.path.stat().st_size else []
        return stats_to_public_dict(summarize(records, [task.task_id for task in self.tasks]))

    def _session(self, payload: dict[str, Any]) -> dict[str, Any]:
        session_id = str(payload.get("session_id", ""))
        session = self.sessions.get(session_id)
        if session is None:
            raise CollectionError("unknown session")
        return session


def make_handler(app: CollectionApp) -> type[BaseHTTPRequestHandler]:
    token = str(app.config.get("researcher_token") or "")

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args: Any) -> None:
            # Do not log request bodies or participant text.
            sys.stderr.write("%s %s\n" % (self.command, urlparse(self.path).path))

        def do_GET(self) -> None:
            path = urlparse(self.path).path
            if path == "/api/config":
                return self._json(200, app.public_config())
            if path == "/api/admin/stats":
                if not token or self.headers.get("X-Researcher-Token") != token:
                    return self._json(403, {"error": "admin disabled or unauthorized"})
                return self._json(200, app.stats())
            return self._static(path)

        def do_POST(self) -> None:
            path = urlparse(self.path).path
            try:
                payload = self._read_json()
                if path == "/api/session":
                    return self._json(200, app.start_session(payload))
                if path == "/api/consent":
                    return self._json(200, app.save_consent(payload))
                if path == "/api/submit":
                    return self._json(200, app.submit(payload))
            except (CollectionError, IdError, PiiError, ImmutabilityError, ValueError, json.JSONDecodeError) as exc:
                return self._json(400, {"error": str(exc)})
            return self._json(404, {"error": "not found"})

        def _read_json(self) -> dict[str, Any]:
            length = int(self.headers.get("Content-Length") or 0)
            if length > MAX_BODY:
                raise CollectionError("payload too large")
            raw = self.rfile.read(length) if length else b"{}"
            data = json.loads(raw.decode("utf-8"))
            if not isinstance(data, dict):
                raise CollectionError("expected object")
            return data

        def _json(self, code: int, payload: dict[str, Any]) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _static(self, path: str) -> None:
            rel = "index.html" if path in {"", "/"} else path.lstrip("/")
            dest = (STATIC / rel).resolve()
            if STATIC.resolve() not in dest.parents and dest != STATIC.resolve():
                return self._json(403, {"error": "forbidden"})
            if dest.suffix.lower() in {".jsonl", ".json"}:
                return self._json(403, {"error": "forbidden"})
            if dest.is_symlink():
                return self._json(403, {"error": "forbidden"})
            if not dest.is_file():
                return self._json(404, {"error": "not found"})
            data = dest.read_bytes()
            ctype = "text/html; charset=utf-8"
            if dest.suffix == ".css":
                ctype = "text/css; charset=utf-8"
            elif dest.suffix == ".js":
                ctype = "application/javascript; charset=utf-8"
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

    return Handler


def main(argv: list[str] | None = None) -> int:
    config = _load_config()
    try:
        app = CollectionApp(config)
    except LaunchBlocked as exc:
        print(str(exc), file=sys.stderr)
        return 2
    host = str(config.get("host", "127.0.0.1"))
    port = int(config.get("port", 8765))
    server = ThreadingHTTPServer((host, port), make_handler(app))
    print(f"MyanglishNorm collection ({app.mode}) http://{host}:{port}")
    print("Engine is not loaded. No human data is created until a participant submits.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
