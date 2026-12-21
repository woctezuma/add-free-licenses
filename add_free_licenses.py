import argparse
import logging
import os

from src.batch_utils import batch_process
from src.cache_utils import save_activated_licenses
from src.cookie_utils import load_cookies
from src.get_utils import get_free_ids, get_owned_ids
from src.time_utils import get_wait_time, is_rate_limited

logger = logging.getLogger(__name__)

STEAM_ID = os.environ.get("STEAM_ID", "wokuma")

FREE_PACKAGES_URL = "https://github.com/Citrinate/FreePackages"


def parse_args(args=None):
    parser = argparse.ArgumentParser(
        description="Automatically add free licenses on Steam.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="list the licenses that would be added, without claiming them",
    )
    return parser.parse_args(args)


def main(dry_run=False):
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    logger.warning(
        "Consider switching to the ASF plugin FreePackages: %s",
        FREE_PACKAGES_URL,
    )

    free_ids = get_free_ids()

    owned_ids = get_owned_ids(
        steam_id=STEAM_ID,
        cookies=load_cookies(),
        force_update=False,
    )

    new_free_ids = set(free_ids).difference(owned_ids)
    logger.info("There are %d license IDs to add to your account.", len(new_free_ids))

    if dry_run:
        logger.info("Dry run: no license added. IDs: %s", sorted(new_free_ids))
        return

    if is_rate_limited():
        logger.warning("You are rate-limited. Wait for %d seconds.", get_wait_time())
    else:
        newly_activated_ids = batch_process(new_free_ids)
        logger.info("Activated ids: %s", newly_activated_ids)
        if len(newly_activated_ids) > 0:
            save_activated_licenses(owned_ids + newly_activated_ids)


if __name__ == "__main__":
    main(dry_run=parse_args().dry_run)
