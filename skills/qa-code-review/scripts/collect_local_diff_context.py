#!/usr/bin/env python3
"""Collect read-only local git diff context for QA code review."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


DEFAULT_TARGETS = ("origin/main", "main", "master")


def run_git(args: list[str], cwd: Path) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=cwd,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(f"git {' '.join(args)} failed: {detail}")
    return result.stdout.rstrip("\n")


def git_ref_exists(ref: str, cwd: Path) -> bool:
    result = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", ref],
        cwd=cwd,
        check=False,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return result.returncode == 0


def resolve_target_branch(requested: str | None, cwd: Path) -> str:
    if requested:
        if git_ref_exists(requested, cwd):
            return requested
        raise RuntimeError(f"target branch/ref not found: {requested}")

    for candidate in DEFAULT_TARGETS:
        if git_ref_exists(candidate, cwd):
            return candidate

    raise RuntimeError(
        "could not resolve a target branch. Pass --target-branch explicitly."
    )


def collect_context(cwd: Path, target_branch: str | None) -> dict[str, object]:
    repo_root = Path(run_git(["rev-parse", "--show-toplevel"], cwd))
    current_branch = run_git(["branch", "--show-current"], repo_root) or "HEAD"
    target = resolve_target_branch(target_branch, repo_root)
    merge_base = run_git(["merge-base", target, "HEAD"], repo_root)
    committed_changed_files = run_git(
        ["diff", "--name-status", f"{target}...HEAD"], repo_root
    ).splitlines()
    working_tree_changed_files = run_git(
        ["diff", "--name-status", "HEAD"], repo_root
    ).splitlines()
    untracked_files = run_git(
        ["ls-files", "--others", "--exclude-standard"], repo_root
    ).splitlines()
    changed_files = committed_changed_files + working_tree_changed_files
    changed_files.extend(f"A\t{path}" for path in untracked_files)
    committed_stat = run_git(["diff", "--stat", f"{target}...HEAD"], repo_root)
    working_tree_stat = run_git(["diff", "--stat", "HEAD"], repo_root)
    committed_diff = run_git(["diff", f"{target}...HEAD"], repo_root)
    working_tree_diff = run_git(["diff", "HEAD"], repo_root)

    return {
        "repo_root": str(repo_root),
        "current_branch": current_branch,
        "target_branch": target,
        "merge_base": merge_base,
        "changed_files": changed_files,
        "committed_changed_files": committed_changed_files,
        "working_tree_changed_files": working_tree_changed_files,
        "untracked_files": untracked_files,
        "stat": "\n".join(
            part
            for part in (
                section("Committed diff stat", committed_stat),
                section("Working tree diff stat", working_tree_stat),
            )
            if part
        ),
        "diff": "\n\n".join(
            part
            for part in (
                section("Committed diff", committed_diff),
                section("Working tree diff", working_tree_diff),
                section("Untracked files", "\n".join(untracked_files)),
            )
            if part
        ),
    }


def section(title: str, content: str) -> str:
    if not content:
        return ""
    return f"## {title}\n{content}"


def render_text(context: dict[str, object]) -> str:
    changed_files = "\n".join(context["changed_files"]) or "(none)"
    stat = context["stat"] or "(no diff stat)"
    diff = context["diff"] or "(no diff)"
    return "\n".join(
        [
            f"Repo root: {context['repo_root']}",
            f"Current branch: {context['current_branch']}",
            f"Target branch: {context['target_branch']}",
            f"Merge base: {context['merge_base']}",
            "",
            "Changed files:",
            changed_files,
            "",
            "Diff stat:",
            stat,
            "",
            "Unified diff:",
            diff,
        ]
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Collect local git diff context without modifying the repository."
    )
    parser.add_argument(
        "--target-branch",
        help="Target branch/ref to compare against. Defaults to origin/main, main, then master.",
    )
    parser.add_argument(
        "--output-json",
        action="store_true",
        help="Emit machine-readable JSON instead of text.",
    )
    args = parser.parse_args()

    try:
        context = collect_context(Path.cwd(), args.target_branch)
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.output_json:
        print(json.dumps(context, indent=2))
    else:
        print(render_text(context))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
