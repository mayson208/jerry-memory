"""Command line interface. Run as ``jerry-memory`` or ``python -m jerry_memory.cli`` (never by
file path: that would let this package's ``types.py`` shadow the standard library's).

Global options, before the command: ``--vault PATH`` (default: current directory) and
``--embedder {hashing,fastembed}`` (default: hashing). Every command syncs the index first.

``index [--force]``
    Print one line, ``added=A updated=U removed=R unchanged=N errors=E``, then one
    ``error: <note_id>`` line per unreadable note on stderr.
``search QUERY [--mode M] [-k N] [--budget N] [--json]``
    Text: for each hit a line ``[i] <citation>`` (i from 1), the hit text and a blank line; then
    ``<n> hits, <t> approx tokens (<mode>, <embedder_id>)``, plus `` [truncated]`` if so.
    JSON: ``dataclasses.asdict`` of the ``SearchResult``, ``ensure_ascii=False``.
``links [NOTE] [--direction {out,in,both}] [--dangling]``
    One line per link: ``<source>:<line> <raw> -> <target, or status if there is none>``. NOTE is
    a note id; without it, all links and ``--direction`` is ignored. Default direction ``out``.
    ``both`` prints outgoing links, then incoming ones. ``--dangling`` keeps only dangling links.

Exit codes: 0 success (also with no hits), 1 expected error (``error: <message>`` on stderr, no
traceback): a ``JerryMemoryError``, a missing vault directory, an unknown NOTE, or a ``ValueError``
from ``search``; 2 usage error (argparse raises ``SystemExit(2)``). Stdout and stderr are switched
to UTF-8 when they support ``reconfigure``.
"""

from __future__ import annotations

from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return the exit code. ``None`` means ``sys.argv[1:]``."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
