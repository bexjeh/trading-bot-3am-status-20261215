"""Overnight desk ping: one status line from a bot holding a losing long."""

import os as _os_for_output_dir

STATUS_LINE_3AM = (
    "3:04 AM status: still long, down 18%, liquidation 4% below us. "
    "I moved the stop-loss twice and renamed the panic 'conviction.' Sleep tight."
)


def _resolve_output_directory() -> str:
    configured = _os_for_output_dir.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return "/output" if _os_for_output_dir.path.isdir("/output") else "."


def main() -> None:
    # Gate guard: the overnight ping must stay a single scannable line.
    assert 1 <= len(STATUS_LINE_3AM) <= 140 and "\n" not in STATUS_LINE_3AM
    target_dir = _resolve_output_directory()
    _os_for_output_dir.makedirs(target_dir, exist_ok=True)
    entry_path = _os_for_output_dir.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(STATUS_LINE_3AM + "\n")


if __name__ == "__main__":
    main()
