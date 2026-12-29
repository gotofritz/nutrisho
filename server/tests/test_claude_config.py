"""Tests for the committed Claude Code configuration under `.claude/` (#70)."""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]  # the repository; the server is ROOT / "server"
CLAUDE = ROOT / ".claude"
SETTINGS = json.loads((CLAUDE / "settings.json").read_text())
HOOKS = CLAUDE / "hooks"
AGENTS = (ROOT / "AGENTS.md").read_text()
FEATURES = ROOT / "server" / "docs" / "features"


def hook_commands(settings: dict) -> list[str]:
    """Every hook command a settings file registers, across all events."""
    return [
        hook["command"]
        for groups in settings.get("hooks", {}).values()
        for group in groups
        for hook in group["hooks"]
    ]


def pre_tool_use_groups(matcher: str) -> list[dict]:
    """The PreToolUse groups for one matcher."""
    return [group for group in SETTINGS["hooks"]["PreToolUse"] if group["matcher"] == matcher]


def session_start_groups(command_part: str) -> list[dict]:
    """The SessionStart groups whose hooks run a command containing `command_part`."""
    return [
        group
        for group in SETTINGS["hooks"]["SessionStart"]
        if any(command_part in hook["command"] for hook in group["hooks"])
    ]


@pytest.mark.parametrize("mode", ["troglodyte", "ponytail"])
def test_mode_is_on_for_every_session(mode: str):
    """The mode and its per-prompt tracker are wired, and come back after a compaction."""
    (group,) = session_start_groups(f"{mode}-activate.sh")

    assert group.get("matcher", "*") == "*"
    assert any(f"{mode}-mode-tracker.sh" in command for command in hook_commands(SETTINGS))


def test_branch_hook_fires_on_startup_only():
    """A `*` matcher would re-ask for the branch after every compaction and stall headless runs."""
    (group,) = session_start_groups("branch")

    assert group["matcher"] == "startup"


def test_branch_hook_does_not_block_non_interactive_runs():
    """The branch reminder tells a headless run to carry on rather than wait for an answer."""
    (group,) = session_start_groups("branch")

    assert "non-interactive" in group["hooks"][0]["command"]


def test_agents_cannot_write_code_before_its_test_or_edit_shared_files():
    """The TDD hook (#162) and the one for files frip shares check every Write and Edit."""
    (group,) = pre_tool_use_groups("Write|Edit")

    assert [hook["command"] for hook in group["hooks"]] == [
        'bash "$CLAUDE_PROJECT_DIR"/.claude/hooks/check-tdd.sh',
        'bash "$CLAUDE_PROJECT_DIR"/.claude/hooks/check-shared-files.sh',
    ]


def test_agents_cannot_make_or_push_a_claude_branch():
    """A cloud session's claude/ branch is renamed before it is pushed."""
    (group,) = pre_tool_use_groups("Bash")

    assert [hook["command"] for hook in group["hooks"]] == [
        'bash "$CLAUDE_PROJECT_DIR"/.claude/hooks/check-branch-name.sh'
    ]


def test_hook_scripts_run_through_the_project_dir():
    """Hooks run by absolute path, so they work when the shell is in `src/` or `tests/`."""
    for command in [c for c in hook_commands(SETTINGS) if ".claude/hooks/" in c]:
        script = re.search(r'"\$CLAUDE_PROJECT_DIR"/(\.claude/hooks/\S+\.sh)', command)
        assert script is not None, command
        assert (ROOT / script.group(1)).exists()


@pytest.mark.parametrize(
    "rule",
    [
        "Bash(make qa)",
        "Bash(make -C server qa)",
        "Bash(make -C server test *)",
        "Bash(make -C server test-cov *)",
        "Bash(make test *)",
        "Bash(make test-cov)",
        "Bash(make test-cov *)",
        "Bash(uv run pytest *)",
        "Bash(uv run ruff *)",
        "Bash(uv run ty *)",
        "Bash(git status *)",
        "Bash(git diff *)",
        "Bash(git log *)",
        "Bash(make -C extension qa)",
        "Bash(make -C extension test)",
        "Bash(make -C extension test *)",
    ],
)
def test_mandated_commands_are_allowed_without_a_prompt(rule: str):
    """The commands AGENTS.md requires run without a permission prompt."""
    assert rule in SETTINGS["permissions"]["allow"]


def test_local_settings_are_git_ignored():
    """Personal overrides of the shared settings never get committed."""
    ignored = (ROOT / ".gitignore").read_text().splitlines()

    assert ".claude/settings.local.json" in ignored


def test_every_skill_is_discoverable():
    """Claude Code only finds skills laid out as `.claude/skills/<name>/SKILL.md`."""
    skills = CLAUDE / "skills"

    assert not list(skills.glob("*.md"))
    for directory in skills.iterdir():
        assert (directory / "SKILL.md").exists(), directory.name


def test_agents_md_imports_every_shared_rule():
    """Claude Code reads a rule in `.agents/rules/` only when AGENTS.md imports it."""
    imported = set(re.findall(r"^@\.agents/rules/([\w-]+\.md)$", AGENTS, flags=re.M))

    assert imported == {path.name for path in (ROOT / ".agents" / "rules").glob("*.md")}


def test_initial_context_is_gone():
    """AGENTS.md carries the architecture summary; nothing points at the old file."""
    assert not (ROOT / "docs" / "initial-context.md").exists()
    for doc in (ROOT / "AGENTS.md", ROOT / "README.md", ROOT / "docs" / "developer-guide.md"):
        assert "initial-context" not in doc.read_text(), doc.name


def test_agents_md_indexes_every_feature_note():
    """Each note in `docs/features/` is listed in AGENTS.md, and each listed note exists."""
    listed = set(re.findall(r"docs/features/([\w-]+\.md)", AGENTS))
    present = {path.name for path in FEATURES.glob("*.md")}

    assert listed
    assert listed == present
