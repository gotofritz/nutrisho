"""Tests for the GitHub Actions workflows: token scope, pinning and run limits."""

import json
import re
import subprocess
from pathlib import Path
from typing import Any

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]  # the repository; the server is ROOT / "server"
# frip shares these between repositories, and they are checked where they start.
SHARED = {"ci-javascript.yml", "ci-python.yml", "release-extension.yml", "release-python.yml"}
WORKFLOWS = [
    path
    for path in sorted((ROOT / ".github" / "workflows").glob("*.yml"))
    if path.name not in SHARED
]
SHA_PIN = re.compile(r"^[\w.-]+/[\w.-]+@[0-9a-f]{40}$")
EXACT_VERSION = re.compile(r"^\d+\.\d+\.\d+$")

workflow_files = pytest.mark.parametrize("path", WORKFLOWS, ids=lambda path: path.name)


def load(path: Path) -> dict[str, Any]:
    """Parse a workflow file."""
    return yaml.safe_load(path.read_text())


def steps(workflow: dict[str, Any]) -> list[dict[str, Any]]:
    """Every step of every job in a workflow."""
    return [step for job in workflow["jobs"].values() for step in job["steps"]]


def steps_using(workflow: dict[str, Any], action: str) -> list[dict[str, Any]]:
    """The steps that run the given action, e.g. `astral-sh/setup-uv`."""
    return [step for step in steps(workflow) if step.get("uses", "").startswith(f"{action}@")]


def run_lines(workflow: dict[str, Any]) -> str:
    """All `run:` scripts of a workflow, joined."""
    return "\n".join(step.get("run", "") for step in steps(workflow))


def test_there_are_workflows():
    """The parametrised tests below have something to check."""
    assert WORKFLOWS


@workflow_files
def test_token_is_read_only_by_default(path: Path):
    """The workflow-level token can only read contents."""
    assert load(path)["permissions"] == {"contents": "read"}


@workflow_files
def test_no_job_widens_the_token(path: Path):
    """Only the shared release workflows write, and those are checked where they start."""
    for job in load(path)["jobs"].values():
        assert "permissions" not in job


@workflow_files
def test_actions_are_pinned_to_commit_shas(path: Path):
    """Every action is pinned to a full commit SHA, which a tag move cannot change."""
    for step in steps(load(path)):
        if "uses" in step:
            assert SHA_PIN.match(step["uses"]), step["uses"]


@workflow_files
def test_actions_run_on_their_own_node_version(path: Path):
    """No action needs to be forced onto a newer Node runtime."""
    assert "FORCE_JAVASCRIPT_ACTIONS_TO_NODE24" not in path.read_text()


TERRAFORM_WORKFLOW = ROOT / ".github/workflows/terraform.yml"


def test_terraform_runs_one_at_a_time():
    """Every run works on the same state, so all wait in one group and none is cancelled midway."""
    concurrency = load(TERRAFORM_WORKFLOW)["concurrency"]

    assert "github.ref" not in concurrency["group"]
    assert concurrency["cancel-in-progress"] is False


@pytest.mark.parametrize(
    "path", [p for p in WORKFLOWS if p != TERRAFORM_WORKFLOW], ids=lambda path: path.name
)
def test_superseded_runs_are_grouped(path: Path):
    """A newer run on the same ref cancels or queues behind the older one."""
    concurrency = load(path)["concurrency"]

    assert "github.ref" in concurrency["group"]
    assert "cancel-in-progress" in concurrency


@workflow_files
def test_every_job_has_a_timeout(path: Path):
    """A hung job stops long before the six-hour default."""
    for job in load(path)["jobs"].values():
        assert 0 < job["timeout-minutes"] <= 30


@workflow_files
def test_uv_version_is_pinned(path: Path):
    """setup-uv installs one exact uv version, not whatever is latest."""
    for step in steps_using(load(path), "astral-sh/setup-uv"):
        assert EXACT_VERSION.match(step["with"]["version"])


# frip's: runs `make audit` where there is a pnpm-lock.yaml, so only in the extension.
AUDIT_WORKFLOW = ROOT / ".github/workflows/audit-javascript.yml"


@pytest.mark.parametrize(
    "path",
    [p for p in WORKFLOWS if p != AUDIT_WORKFLOW],
    ids=lambda path: path.name,
)
def test_only_the_extension_workflows_set_up_node(path: Path):
    """The server has no Node toolchain since Tailwind went, so only the extension's jobs use pnpm."""
    assert not steps_using(load(path), "pnpm/action-setup")
    assert not steps_using(load(path), "actions/setup-node")
    assert "pnpm" not in run_lines(load(path))


@workflow_files
def test_nothing_is_installed_outside_the_lockfiles(path: Path):
    """No step installs packages with pip or apt; uv uses the lockfile."""
    scripts = run_lines(load(path))

    assert "pip install" not in scripts
    assert "apt-get" not in scripts


def test_there_is_no_node_project_outside_the_extension():
    """No package.json or pnpm lockfile for the server: its stylesheets are plain CSS."""
    for directory in (ROOT, ROOT / "server"):
        for name in ("package.json", "pnpm-lock.yaml", "pnpm-workspace.yaml"):
            assert not (directory / name).exists(), directory / name


def triggers(path: Path) -> dict[str, Any]:
    """The `on:` block of a workflow, which PyYAML reads as the key True."""
    return yaml.safe_load(path.read_text())[True]


def test_the_specs_are_checked_on_every_change():
    """Both parts' tests name scenarios, so a change to either runs the check, and it is required."""
    path = ROOT / ".github/workflows/specs.yml"
    (job,) = load(path)["jobs"].values()

    assert set(triggers(path)) == {"push", "pull_request"}
    assert not {"paths", "paths-ignore"} & set(triggers(path)["pull_request"] or {})
    assert "if" not in job
    assert "make scenarios" in run_lines(load(path))
    assert '"specs",' in (ROOT / "infra" / "main.tf").read_text()


def git(repo: Path, *args: str) -> str:
    """Run git in `repo` as a throwaway committer and return its output."""
    return subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


SCRIPTS = ROOT / ".github" / "scripts"


@pytest.mark.parametrize(
    ("changed", "python", "javascript"),
    [
        (["extension/src/clip.ts"], "false", "true"),
        (["extension/package.json", "extension/README.md"], "false", "true"),
        (["extension/src/Main.ts"], "false", "true"),
        (["extension/Makefile"], "true", "true"),
        (["server/src/recipes/models.py"], "true", "false"),
        (["extension/src/clip.ts", "AGENTS.md"], "true", "true"),
        (["docs/developer-guide.md"], "true", "false"),
        ([".github/workflows/ci-javascript.yml"], "true", "true"),
        ([".github/scripts/code-changed.sh"], "true", "true"),
        ([".pre-commit-config.yaml"], "true", "true"),
        (["Makefile"], "true", "true"),
        (["mk/common.mk"], "true", "true"),
        (["server/mk/python.mk"], "true", "false"),
        (["server/tests/api_examples/save.json"], "true", "true"),
        (["server/src/recipes/static/css/style.css"], "true", "true"),
        (["server/src/recipes/static/fonts/lobster/OFL.txt"], "true", "true"),
        (["server/src/recipes/static/img/plate-lineout.webp"], "true", "true"),
        (["server/src/recipes/static/js/app.js"], "true", "false"),
    ],
)
def test_the_shared_ci_runs_for_the_files_each_part_covers(
    changed: list[str], python: str, javascript: str, tmp_path: Path
):
    """The shared CI workflows ask code-changed.sh whether a pull request concerns a language."""
    git(tmp_path, "init", "--quiet")
    git(tmp_path, "commit", "--quiet", "--allow-empty", "-m", "base")
    for name in changed:
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text("changed")
    git(tmp_path, "add", ".")
    git(tmp_path, "commit", "--quiet", "-m", "change")

    assert code_changed(tmp_path, "HEAD^1", "python") == f"code={python}"
    assert code_changed(tmp_path, "HEAD^1", "javascript") == f"code={javascript}"
    assert code_changed(tmp_path, "0" * 40, "javascript") == "code=true"


def code_changed(repo: Path, base: str, language: str) -> str:
    """What code-changed.sh prints in `repo`."""
    return subprocess.run(
        ["bash", str(SCRIPTS / "code-changed.sh"), base, language],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


@pytest.mark.parametrize("name", ["audit-javascript.yml", "audit-python.yml"])
def test_the_audits_run_weekly(name: str):
    """A new advisory against an unchanged lockfile still turns the audit red."""
    assert triggers(ROOT / ".github/workflows" / name)["schedule"]


PR_TITLE = ROOT / ".github/workflows/pr-title.yml"


def test_pr_titles_are_linted_when_opened_or_edited():
    """The PR title becomes the squash-merge subject, so CI checks it on every change (#68)."""
    on = triggers(PR_TITLE)

    assert set(on) == {"pull_request"}
    assert {"opened", "edited", "reopened", "synchronize"} <= set(on["pull_request"]["types"])


def test_pr_title_is_checked_with_commitizen_from_the_environment():
    """`cz check` lints the title, passed through `env` so it is never spliced into the script."""
    workflow = load(PR_TITLE)
    (step,) = [step for step in steps(workflow) if "cz check" in step.get("run", "")]

    assert step["env"]["PR_TITLE"] == "${{ github.event.pull_request.title }}"
    assert '--message "$PR_TITLE"' in step["run"]
    assert "github.event" not in step["run"]


def test_each_check_has_a_name_of_its_own():
    """A required check goes by its job's name, or its key without one, so no two are the same."""
    names = [job.get("name", key) for path in WORKFLOWS for key, job in load(path)["jobs"].items()]

    assert len(names) == len(set(names))


def test_the_parts_have_what_the_shared_workflows_look_for():
    """The browser tests, and both releases, run only for a folder that has these."""
    assert re.search(r"(?m)^e2e:", (ROOT / "server" / "Makefile").read_text())
    for name in ("pyproject.toml", "uv.lock", "CHANGELOG.md"):
        assert (ROOT / "server" / name).exists(), name
    for name in ("package.json", "pnpm-lock.yaml", ".nvmrc", ".cz.toml", "CHANGELOG.md"):
        assert (ROOT / "extension" / name).exists(), name
    package = json.loads((ROOT / "extension" / "package.json").read_text())
    assert EXACT_VERSION.match(package["devDependencies"]["web-ext"])
    assert package["packageManager"].startswith("pnpm@")
