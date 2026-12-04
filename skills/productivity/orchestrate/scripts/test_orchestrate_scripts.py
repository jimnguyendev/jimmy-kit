#!/usr/bin/env python3
"""Black-box tests for the bundled land, gate and context-hook scripts.

Every test builds its own throwaway repositories under a temporary directory: a bare
`origin`, a main checkout cloned from it, and one packet worktree. The GitHub CLI is
replaced by a stub on PATH that records its calls and performs the merge on the bare
origin, so the land flow runs end to end without network access.
"""

from __future__ import annotations

import base64
import importlib.util
import json
import os
import subprocess
import tempfile
import textwrap
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
GATES = SCRIPT_DIR / "gates.sh"
LAND = SCRIPT_DIR / "land.sh"
HOOK = SCRIPT_DIR / "orchestrate-context.sh"

GH_STUB = textwrap.dedent(
    """\
    #!/usr/bin/env bash
    # Minimal gh stand-in: one PR (#7) whose merge fast-forwards the bare origin.
    echo "$*" >>"$STUB_LOG"
    case "$1 $2" in
      "pr list") if [ -n "${STUB_PR_APPEARS:-}" ] && [ -f "$STUB_ORIGIN.creates" ]; then echo 7; else echo ""; fi ;;
      "pr create")
        n=$(( $(cat "$STUB_ORIGIN.creates" 2>/dev/null || echo 0) + 1 )); echo "$n" >"$STUB_ORIGIN.creates"
        if [ "$n" -le "${STUB_CREATE_FAILS:-0}" ]; then echo "HTTP 400: Validation Failed (head branch not ready)" >&2; exit 1; fi
        echo "https://github.com/example/repo/pull/7" ;;
      "pr view")
        case "$*" in
          *mergeable*) echo MERGEABLE ;;
          *state*) if [ -f "$STUB_ORIGIN.merged" ]; then echo MERGED; else echo OPEN; fi ;;
        esac ;;
      "pr merge")
        [ -z "${STUB_MERGE_FAIL:-}" ] || { echo "merge refused" >&2; exit 1; }
        sha=""; prev=""
        for a in "$@"; do [ "$prev" = "--match-head-commit" ] && sha="$a"; prev="$a"; done
        [ -n "$sha" ] || { echo "no --match-head-commit" >&2; exit 1; }
        git -C "$STUB_ORIGIN" update-ref refs/heads/main "$sha"
        touch "$STUB_ORIGIN.merged" ;;
      *) echo "unexpected gh call: $*" >&2; exit 1 ;;
    esac
    """
)


CALLER_PREFIXES = ("ORCH_", "GITLAB_")
CALLER_NAMES = ("GITHUB_TOKEN", "GH_TOKEN")


def hermetic_env() -> dict:
    return {
        k: v
        for k, v in os.environ.items()
        if not k.startswith(CALLER_PREFIXES) and k not in CALLER_NAMES
    }


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True
    ).stdout.strip()


class Repos:
    """origin (bare) · main checkout · packet worktree, plus a gate file and a gh stub."""

    def __init__(self, gates: str = "build: test -f feature.txt\n") -> None:
        self.tmp = tempfile.TemporaryDirectory(prefix="orchestrate-scripts-")
        self.root = Path(os.path.realpath(self.tmp.name))
        self.origin = self.root / "origin.git"
        self.repo = self.root / "repo"
        self.wt = self.root / "repo-wt" / "001-feature"
        self.bin = self.root / "bin"
        self.log = self.root / "gh.log"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(self.origin)], check=True)
        subprocess.run(["git", "clone", "-q", str(self.origin), str(self.repo)], check=True, capture_output=True)
        for key, value in (("user.email", "t@example.com"), ("user.name", "t"), ("commit.gpgsign", "false")):
            git(self.repo, "config", key, value)
        (self.repo / ".gitignore").write_text(".orchestrate/\n", encoding="utf-8")
        (self.repo / "README.md").write_text("base\n", encoding="utf-8")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "base")
        git(self.repo, "push", "-q", "origin", "main")
        git(self.repo, "remote", "set-head", "origin", "main")
        state = self.repo / ".orchestrate"
        state.mkdir()
        (state / "gates").write_text(gates, encoding="utf-8")
        git(self.repo, "worktree", "add", "-q", "-b", "p001-feature", str(self.wt), "main")
        (self.wt / "feature.txt").write_text("feature\n", encoding="utf-8")
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-q", "-m", "feature")
        self.bin.mkdir()
        stub = self.bin / "gh"
        stub.write_text(GH_STUB, encoding="utf-8")
        stub.chmod(0o755)

    def env(self, **extra: str) -> dict:
        env = hermetic_env()
        env.update(
            {
                "PATH": f"{self.bin}{os.pathsep}{env['PATH']}",
                "STUB_LOG": str(self.log),
                "STUB_ORIGIN": str(self.origin),
                "ORCH_FORGE": "github",
                "ORCH_MERGE_WAIT": "6",
                "ORCH_MAX_LOAD": "0",
                "ORCH_CREATE_SLEEP": "0",
                "TMPDIR": str(self.root),
                "GIT_CONFIG_GLOBAL": str(self.root / "gitconfig"),
            }
        )
        env.update(extra)
        return env

    def run(self, *cmd: str, stdin: str | None = None, **extra: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            list(cmd), cwd=self.root, env=self.env(**extra), input=stdin,
            capture_output=True, text=True, check=False,
        )

    def origin_has_branch(self, name: str) -> bool:
        return bool(git(self.origin, "branch", "--list", name))

    def __enter__(self) -> "Repos":
        (self.root / "gitconfig").write_text(
            "[user]\n\temail = t@example.com\n\tname = t\n[commit]\n\tgpgsign = false\n", encoding="utf-8"
        )
        return self

    def __exit__(self, *_: object) -> None:
        self.tmp.cleanup()


class GatesTests(unittest.TestCase):
    def test_all_gates_pass(self) -> None:
        with Repos("build: test -f feature.txt\n# comment\n\nlint: true\n") as r:
            result = r.run("bash", str(GATES), str(r.wt))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("ok   build", result.stdout)
            self.assertIn("gates: all 2 ok", result.stdout)

    def test_first_failure_stops_and_names_log(self) -> None:
        with Repos("build: true\ntest: echo boom; exit 3\nlater: touch ran-later\n") as r:
            result = r.run("bash", str(GATES), str(r.wt))
            self.assertEqual(result.returncode, 1)
            self.assertIn("FAIL test", result.stdout)
            self.assertFalse((r.wt / "ran-later").exists())
            log = r.root / f"gates-{r.wt.name}" / "test.log"
            self.assertIn("boom", log.read_text(encoding="utf-8"))

    def test_missing_or_empty_gate_file_is_a_usage_error(self) -> None:
        with Repos("# nothing here\n") as r:
            self.assertEqual(r.run("bash", str(GATES), str(r.wt)).returncode, 2)
            missing = r.run("bash", str(GATES), str(r.wt), ORCH_GATES_FILE=str(r.root / "none"))
            self.assertEqual(missing.returncode, 2)

    def test_gate_limited_to_paths_is_skipped_when_diff_misses_them(self) -> None:
        gates = "any: true\nweb @web/**: touch ran-web\ndocs @*.txt,notes/**: touch ran-docs\n"
        with Repos(gates) as r:
            skipped = r.run("bash", str(GATES), "--base", "main", str(r.wt))
            self.assertEqual(skipped.returncode, 0, skipped.stdout + skipped.stderr)
            self.assertIn("ok   any", skipped.stdout)
            self.assertIn("SKIP web: no changed path matches web/**", skipped.stdout)
            self.assertIn("ok   docs", skipped.stdout)
            self.assertFalse((r.wt / "ran-web").exists())
            self.assertTrue((r.wt / "ran-docs").exists())
            self.assertIn("2 ran (any docs), 1 skipped (web)", skipped.stdout)
            everything = r.run("bash", str(GATES), "--base", "main", str(r.wt), ORCH_GATES_ALL="1")
            self.assertIn("ok   web", everything.stdout)
            self.assertIn("gates: all 3 ok", everything.stdout)
            (r.wt / "web").mkdir()
            (r.wt / "web" / "app.ts").write_text("x\n", encoding="utf-8")
            git(r.wt, "add", "-A")
            git(r.wt, "commit", "-q", "-m", "web")
            touched = r.run("bash", str(GATES), "--base", "main", str(r.wt))
            self.assertIn("ok   web", touched.stdout)
            self.assertIn("gates: all 3 ok", touched.stdout)
            without_base = r.run("bash", str(GATES), str(r.wt))
            self.assertIn("gates: all 3 ok", without_base.stdout)

    def test_malformed_line_is_rejected(self) -> None:
        with Repos("just a command without a name\n") as r:
            self.assertEqual(r.run("bash", str(GATES), str(r.wt)).returncode, 2)


class LandTests(unittest.TestCase):
    def test_gate_failure_pushes_nothing_and_keeps_worktree(self) -> None:
        with Repos("build: exit 1\n") as r:
            result = r.run("bash", str(LAND), str(r.wt), "feature")
            self.assertEqual(result.returncode, 1)
            self.assertIn("gates failed; nothing was pushed", result.stderr)
            self.assertFalse(r.origin_has_branch("p001-feature"))
            self.assertTrue(r.wt.exists())
            self.assertFalse(r.log.exists(), "gh must not be called when a gate fails")

    def test_dirty_worktree_is_refused(self) -> None:
        with Repos() as r:
            (r.wt / "scratch.txt").write_text("x", encoding="utf-8")
            result = r.run("bash", str(LAND), str(r.wt), "feature")
            self.assertEqual(result.returncode, 1)
            self.assertIn("uncommitted or untracked", result.stderr)

    def test_main_checkout_is_refused(self) -> None:
        with Repos() as r:
            self.assertEqual(r.run("bash", str(LAND), str(r.repo), "feature").returncode, 1)

    def test_success_merges_with_head_sha_then_removes_worktree(self) -> None:
        with Repos() as r:
            # main moves on after the worktree was cut: land must merge it in before gating.
            (r.repo / "other.txt").write_text("other\n", encoding="utf-8")
            git(r.repo, "add", "other.txt")
            git(r.repo, "commit", "-q", "-m", "other")
            git(r.repo, "push", "-q", "origin", "main")
            result = r.run("bash", str(LAND), str(r.wt), "feature")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            calls = r.log.read_text(encoding="utf-8")
            merged_head = git(r.origin, "rev-parse", "main")
            self.assertIn(f"--match-head-commit {merged_head}", calls)
            files = git(r.origin, "ls-tree", "--name-only", "main").split()
            self.assertIn("feature.txt", files)
            self.assertIn("other.txt", files)
            self.assertFalse(r.wt.exists())
            self.assertEqual(git(r.repo, "rev-parse", "HEAD"), merged_head)

    def test_refused_merge_keeps_worktree(self) -> None:
        with Repos() as r:
            result = r.run("bash", str(LAND), str(r.wt), "feature", STUB_MERGE_FAIL="1")
            self.assertEqual(result.returncode, 1)
            self.assertIn("worktree kept", result.stderr)
            self.assertTrue(r.wt.exists())


class FakeGitLab:
    """The three merge-request calls of land_gitlab, on 127.0.0.1. Create answers 400 `fail_creates` times."""

    def __init__(self, origin: Path, fail_creates: int = 0) -> None:
        outer = self
        self.origin, self.fail_creates, self.creates, self.tokens = origin, fail_creates, 0, set()
        self.created = False

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *_: object) -> None:
                pass

            def reply(self, code: int, body: object) -> None:
                data = json.dumps(body).encode()
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def route(self, method: str) -> None:
                outer.tokens.add(self.headers.get("PRIVATE-TOKEN", ""))
                if method == "POST":
                    self.rfile.read(int(self.headers.get("Content-Length", 0)))
                url = urlparse(self.path)
                if method == "GET" and url.path.endswith("/merge_requests"):
                    return self.reply(200, [{"iid": 5}] if outer.created else [])
                if method == "POST" and url.path.endswith("/merge_requests"):
                    outer.creates += 1
                    if outer.creates <= outer.fail_creates:
                        return self.reply(400, {"message": "source branch does not exist yet"})
                    outer.created = True
                    return self.reply(201, {"iid": 5})
                if method == "GET" and url.path.endswith("/merge_requests/5"):
                    return self.reply(200, {"detailed_merge_status": "mergeable"})
                if method == "PUT" and url.path.endswith("/merge_requests/5/merge"):
                    sha = parse_qs(url.query)["sha"][0]
                    git(outer.origin, "update-ref", "refs/heads/main", sha)
                    return self.reply(200, {"state": "merged"})
                self.reply(404, {"message": "unexpected " + method + " " + self.path})

            def do_GET(self) -> None:
                self.route("GET")

            def do_POST(self) -> None:
                self.route("POST")

            def do_PUT(self) -> None:
                self.route("PUT")

        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)

    @property
    def api(self) -> str:
        return f"http://127.0.0.1:{self.server.server_port}"

    def __enter__(self) -> "FakeGitLab":
        self.thread.start()
        return self

    def __exit__(self, *_: object) -> None:
        self.server.shutdown()
        self.server.server_close()


GATE_COUNTER = 'build: echo run >>"$GATE_COUNT"; test -f feature.txt\n'


class LandEnforcementTests(unittest.TestCase):
    """The land incidents of one sprint: gates under load, a forge 400 after green gates, a 15-minute rerun."""

    # Incident 1: 3 of 14 lands failed on timing tests under load and passed unchanged on rerun.
    def test_busy_machine_blocks_the_gates_and_exits_three(self) -> None:
        with Repos(GATE_COUNTER) as r:
            counter = r.root / "gate-runs"
            result = r.run("bash", str(LAND), str(r.wt), "feature", GATE_COUNT=str(counter),
                           ORCH_MAX_LOAD="1", ORCH_LOADAVG="9.5", ORCH_LOAD_WAIT="2", ORCH_LOAD_POLL="1")
            self.assertEqual(result.returncode, 3, result.stdout + result.stderr)
            self.assertIn("waiting for a quiet machine: load 9.5 > 1", result.stdout)
            self.assertIn("ORCH_MAX_LOAD", result.stderr)
            self.assertFalse(counter.exists(), "gates must not start on a busy machine")
            self.assertFalse(r.origin_has_branch("p001-feature"))
            self.assertTrue(r.wt.exists())

    def test_quiet_machine_runs_the_gates(self) -> None:
        with Repos(GATE_COUNTER) as r:
            counter = r.root / "gate-runs"
            result = r.run("bash", str(LAND), str(r.wt), "feature", GATE_COUNT=str(counter),
                           ORCH_MAX_LOAD="4", ORCH_LOADAVG="0.5")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(counter.read_text(encoding="utf-8").split(), ["run"])

    def test_zero_max_load_disables_the_wait(self) -> None:
        with Repos() as r:
            result = r.run("bash", str(LAND), str(r.wt), "feature", ORCH_MAX_LOAD="0", ORCH_LOADAVG="99")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    # Incident 2: the forge answered 400 to the create call seconds after the push, all gates green.
    def test_github_create_is_retried_until_it_succeeds(self) -> None:
        with Repos() as r:
            result = r.run("bash", str(LAND), str(r.wt), "feature", STUB_CREATE_FAILS="2")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(r.log.read_text(encoding="utf-8").count("pr create"), 3)
            self.assertIn("PR create failed (try 2/5)", result.stdout)

    def test_github_create_retry_reuses_a_pr_that_appeared(self) -> None:
        with Repos() as r:
            result = r.run("bash", str(LAND), str(r.wt), "feature", STUB_CREATE_FAILS="9", STUB_PR_APPEARS="1")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(r.log.read_text(encoding="utf-8").count("pr create"), 1)

    def test_github_final_failure_prints_the_forge_response(self) -> None:
        with Repos() as r:
            result = r.run("bash", str(LAND), str(r.wt), "feature", STUB_CREATE_FAILS="9", ORCH_CREATE_TRIES="3")
            self.assertEqual(result.returncode, 1)
            self.assertIn("after 3 tries", result.stderr)
            self.assertIn("HTTP 400: Validation Failed", result.stderr)
            self.assertTrue(r.wt.exists())

    def gitlab_env(self, api: FakeGitLab, **extra: str) -> dict:
        return dict(ORCH_FORGE="gitlab", GITLAB_TOKEN="secret-token-xyz", GITLAB_API=api.api,
                    GITLAB_PROJECT="group/project", **extra)

    def test_gitlab_create_is_retried_and_merges_with_the_head_sha(self) -> None:
        with Repos() as r, FakeGitLab(r.origin, fail_creates=2) as api:
            result = r.run("bash", str(LAND), str(r.wt), "feature", **self.gitlab_env(api))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(api.creates, 3)
            self.assertEqual(api.tokens, {"secret-token-xyz"})
            self.assertIn("feature.txt", git(r.origin, "ls-tree", "--name-only", "main").split())

    def test_gitlab_final_failure_prints_the_body_and_never_the_token(self) -> None:
        with Repos() as r, FakeGitLab(r.origin, fail_creates=99) as api:
            result = r.run("bash", str(LAND), str(r.wt), "feature", **self.gitlab_env(api, ORCH_CREATE_TRIES="3"))
            self.assertEqual(result.returncode, 1)
            self.assertIn("source branch does not exist yet", result.stderr)
            self.assertIn("after 3 tries", result.stderr)
            self.assertNotIn("secret-token-xyz", result.stdout + result.stderr)
            self.assertEqual(api.creates, 3)

    # Incident 2, cost side: a rerun repeated 15 minutes of gates that had already passed.
    def failed_create_then(self, r: Repos, counter: Path, *args: str, **extra: str) -> subprocess.CompletedProcess:
        first = r.run("bash", str(LAND), str(r.wt), "feature", GATE_COUNT=str(counter),
                      STUB_CREATE_FAILS="99", ORCH_CREATE_TRIES="1")
        self.assertEqual(first.returncode, 1, first.stdout + first.stderr)
        self.assertEqual(counter.read_text(encoding="utf-8").split(), ["run"])
        return r.run("bash", *args, GATE_COUNT=str(counter), STUB_CREATE_FAILS="0", **extra)

    def test_resume_skips_gates_that_already_passed_on_this_commit(self) -> None:
        with Repos(GATE_COUNTER) as r:
            counter = r.root / "gate-runs"
            second = self.failed_create_then(r, counter, str(LAND), "--resume", str(r.wt), "feature")
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            self.assertEqual(counter.read_text(encoding="utf-8").split(), ["run"], "gates must not rerun")
            self.assertIn("skipping them", second.stdout)
            self.assertFalse(r.wt.exists())

    def test_sha_variable_skips_gates_only_for_the_gated_commit(self) -> None:
        with Repos(GATE_COUNTER) as r:
            counter = r.root / "gate-runs"
            head = git(r.wt, "rev-parse", "HEAD")
            second = self.failed_create_then(r, counter, str(LAND), str(r.wt), "feature", ORCH_SKIP_GATES_FOR_SHA=head)
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            self.assertEqual(counter.read_text(encoding="utf-8").split(), ["run"])

    def test_resume_after_a_new_commit_runs_the_gates_again(self) -> None:
        with Repos(GATE_COUNTER) as r:
            counter = r.root / "gate-runs"
            first = r.run("bash", str(LAND), str(r.wt), "feature", GATE_COUNT=str(counter),
                          STUB_CREATE_FAILS="99", ORCH_CREATE_TRIES="1")
            self.assertEqual(first.returncode, 1)
            (r.wt / "late.txt").write_text("not gated\n", encoding="utf-8")
            git(r.wt, "add", "-A")
            git(r.wt, "commit", "-q", "-m", "late")
            second = r.run("bash", str(LAND), "--resume", str(r.wt), "feature", GATE_COUNT=str(counter))
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            self.assertEqual(counter.read_text(encoding="utf-8").split(), ["run", "run"])
            self.assertIn("no gate-green record", second.stdout)

    def test_resume_without_a_record_runs_the_gates(self) -> None:
        with Repos(GATE_COUNTER) as r:
            counter = r.root / "gate-runs"
            result = r.run("bash", str(LAND), "--resume", str(r.wt), "feature", GATE_COUNT=str(counter))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(counter.read_text(encoding="utf-8").split(), ["run"])

    def test_wrong_sha_variable_runs_the_gates(self) -> None:
        with Repos(GATE_COUNTER) as r:
            counter = r.root / "gate-runs"
            result = r.run("bash", str(LAND), str(r.wt), "feature", GATE_COUNT=str(counter),
                           ORCH_SKIP_GATES_FOR_SHA="0" * 40)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(counter.read_text(encoding="utf-8").split(), ["run"])

    def test_a_failed_gate_leaves_no_green_record(self) -> None:
        with Repos(GATE_COUNTER + "late: exit 1\n") as r:
            counter = r.root / "gate-runs"
            first = r.run("bash", str(LAND), str(r.wt), "feature", GATE_COUNT=str(counter))
            self.assertEqual(first.returncode, 1)
            second = r.run("bash", str(LAND), "--resume", str(r.wt), "feature", GATE_COUNT=str(counter))
            self.assertEqual(second.returncode, 1)
            self.assertEqual(counter.read_text(encoding="utf-8").split(), ["run", "run"])


class ContextHookTests(unittest.TestCase):
    def setup_state(self, r: Repos) -> None:
        state = r.repo / ".orchestrate"
        (state / "SPRINT.md").write_text("# Sprint\n", encoding="utf-8")
        (state / "HANDOFF.md").write_text("# Handoff\nNext: land 001\n", encoding="utf-8")

    def test_snapshot_then_resume_in_target_repo(self) -> None:
        with Repos() as r:
            self.setup_state(r)
            stdin = json.dumps({"cwd": str(r.repo), "trigger": "auto"})
            snap = r.run("bash", str(HOOK), "snapshot", stdin=stdin)
            self.assertEqual(snap.returncode, 0, snap.stderr)
            auto = (r.repo / ".orchestrate" / "AUTO-STATE.md").read_text(encoding="utf-8")
            self.assertIn("trigger: auto", auto)
            self.assertIn("## main (last 12 commits)", auto)
            self.assertIn("[p001-feature] ahead=1", auto)
            resume = r.run("bash", str(HOOK), "resume", stdin=json.dumps({"cwd": str(r.repo), "source": "compact"}))
            self.assertIn("Next: land 001", resume.stdout)
            self.assertIn("AUTO-STATE.md", resume.stdout)
            self.assertIn("/ketchup", resume.stdout)

    def test_resume_tells_to_hand_off_after_second_compaction(self) -> None:
        with Repos() as r:
            self.setup_state(r)
            hook = {"cwd": str(r.repo), "session_id": "s-1"}
            r.run("bash", str(HOOK), "snapshot", stdin=json.dumps(hook))
            first = r.run("bash", str(HOOK), "resume", stdin=json.dumps(hook))
            self.assertIn("compacted 1 time(s)", first.stdout)
            self.assertNotIn("INSTRUCTION", first.stdout)
            r.run("bash", str(HOOK), "snapshot", stdin=json.dumps(hook))
            second = r.run("bash", str(HOOK), "resume", stdin=json.dumps(hook))
            self.assertIn("compacted 2 time(s)", second.stdout)
            self.assertIn("tell the owner to continue in a new session", second.stdout)
            other = r.run("bash", str(HOOK), "resume", stdin=json.dumps({**hook, "session_id": "s-2"}))
            self.assertNotIn("INSTRUCTION", other.stdout)
            self.assertEqual(r.run("git", "-C", str(r.repo), "status", "--porcelain").stdout.strip(), "")

    def test_resume_prints_whole_owner_section_past_the_head_limit(self) -> None:
        with Repos() as r:
            self.setup_state(r)
            briefs = "".join(
                f"### {n}. Decision number {n} in one sentence?\n- What it is: brief {n} body.\n" for n in range(1, 4)
            )
            handoff = (
                "# Handoff\nNext: land 001\n\n## Landed\n" + "- packet line\n" * 600
                + "\n## Waiting on owner\n" + briefs + "\n## Next\n1. after the section\n"
            )
            (r.repo / ".orchestrate" / "HANDOFF.md").write_text(handoff, encoding="utf-8")
            self.assertGreater(len(handoff.encode()), 6000)
            resume = r.run("bash", str(HOOK), "resume", stdin=json.dumps({"cwd": str(r.repo)}))
            self.assertEqual(resume.returncode, 0, resume.stderr)
            self.assertIn("truncated: read the full file before the catch-up", resume.stdout)
            section = resume.stdout.split("===== Waiting on owner (complete section of", 1)[1]
            for n in range(1, 4):
                self.assertIn(f"### {n}. Decision number {n} in one sentence?", section)
            self.assertNotIn("1. after the section", section.split("=====", 1)[0])

    def test_resume_small_handoff_is_not_marked_truncated(self) -> None:
        with Repos() as r:
            self.setup_state(r)
            (r.repo / ".orchestrate" / "HANDOFF.md").write_text(
                "# Handoff\nNext: land 001\n\n## Waiting on owner\nNone.\n\n## Next\n1. go\n", encoding="utf-8"
            )
            resume = r.run("bash", str(HOOK), "resume", stdin=json.dumps({"cwd": str(r.repo)}))
            self.assertNotIn("truncated:", resume.stdout)
            self.assertIn("complete section of", resume.stdout)
            self.assertIn("None.", resume.stdout.split("complete section of", 1)[1])

    def test_resume_reports_a_missing_owner_section(self) -> None:
        with Repos() as r:
            self.setup_state(r)
            resume = r.run("bash", str(HOOK), "resume", stdin=json.dumps({"cwd": str(r.repo)}))
            self.assertIn("HANDOFF.md has no Waiting on owner section", resume.stdout)

    def test_targets_file_maps_another_cwd(self) -> None:
        with Repos() as r:
            self.setup_state(r)
            other = r.root / "elsewhere"
            other.mkdir()
            targets = r.root / "targets"
            targets.write_text(f"{other} {r.repo}\n", encoding="utf-8")
            resume = r.run("bash", str(HOOK), "resume", stdin=json.dumps({"cwd": str(other)}), ORCH_TARGETS=str(targets))
            self.assertIn("Next: land 001", resume.stdout)

    def test_targets_paths_may_contain_spaces(self) -> None:
        with Repos() as r:
            self.setup_state(r)
            other = r.root / "my session dir"
            other.mkdir()
            spaced_repo = r.root / "target repo"
            spaced_repo.symlink_to(r.repo)
            targets = r.root / "targets"
            targets.write_text(f"{other} {spaced_repo}\n", encoding="utf-8")
            resume = r.run("bash", str(HOOK), "resume", stdin=json.dumps({"cwd": str(other)}), ORCH_TARGETS=str(targets))
            self.assertIn("Next: land 001", resume.stdout)
            self.assertIn(f"===== {spaced_repo}/.orchestrate/HANDOFF.md", resume.stdout)

    def test_default_branch_falls_back_to_checkout_branch(self) -> None:
        with Repos() as r:
            self.setup_state(r)
            git(r.repo, "remote", "set-head", "origin", "-d")
            git(r.repo, "branch", "-m", "main", "trunk")
            snap = r.run("bash", str(HOOK), "snapshot", stdin=json.dumps({"cwd": str(r.repo)}))
            self.assertEqual(snap.returncode, 0, snap.stderr)
            auto = (r.repo / ".orchestrate" / "AUTO-STATE.md").read_text(encoding="utf-8")
            self.assertIn("## trunk (last 12 commits)", auto)
            self.assertIn("[p001-feature] ahead=1", auto)

    def test_resume_warns_about_a_project_copy_of_land(self) -> None:
        with Repos() as r:
            self.setup_state(r)
            copies = r.repo / ".orchestrate" / "bin"
            copies.mkdir()
            (copies / "land.sh").write_text("#!/bin/sh\n", encoding="utf-8")
            resume = r.run("bash", str(HOOK), "resume", stdin=json.dumps({"cwd": str(r.repo)}))
            self.assertIn("WARNING: " + str(copies / "land.sh") + " is a project copy", resume.stdout)
            self.assertNotIn("gates.sh is a project copy", resume.stdout)

    def test_unrelated_session_is_silent(self) -> None:
        with Repos() as r:
            result = r.run("bash", str(HOOK), "resume", stdin=json.dumps({"cwd": str(r.root)}), ORCH_TARGETS=str(r.root / "none"))
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
