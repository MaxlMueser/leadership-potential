"""Entry point for experiment runs. Scaffold only: training follows in phase 4."""

from __future__ import annotations

import argparse
import logging
from collections.abc import Sequence

import lp

logger = logging.getLogger(__name__)


def main(argv: Sequence[str] | None = None) -> int:
    """Parse the run mode and report that no training is implemented yet.

    Args:
        argv: Command line arguments; defaults to `sys.argv[1:]`.

    Returns:
        The process exit code.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("quick", "full"), default="quick")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    logger.warning(
        "status=not_implemented mode=%s lp_version=%s detail='no model trained, see phase 4'",
        args.mode,
        lp.__version__,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
