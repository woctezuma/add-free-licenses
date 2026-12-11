import datetime

from src.cache_utils import FREE_LICENSES_TIMESTAMP_FNAME, TIMESTAMP_FNAME
from src.json_utils import safe_load_json, safe_save_json

RATE_LIMIT_COOLDOWN_IN_SECONDS = 3600
FREE_LICENSES_CACHE_TTL_IN_SECONDS = 24 * 3600


def get_timestamp():
    return datetime.datetime.now().timestamp()


def load_timestamp(fname):
    timestamp_list = safe_load_json(fname)

    if len(timestamp_list) > 0:
        timestamp = float(timestamp_list[0])
    else:
        timestamp = 0

    return timestamp


def save_timestamp(timestamp, fname):
    return safe_save_json([str(timestamp)], fname)


def load_last_updated_timestamp(fname=TIMESTAMP_FNAME):
    return load_timestamp(fname)


def save_last_updated_timestamp(timestamp=None, fname=TIMESTAMP_FNAME):
    if timestamp is None:
        timestamp = get_timestamp()
    return save_timestamp(timestamp, fname)


def load_free_licenses_timestamp(fname=FREE_LICENSES_TIMESTAMP_FNAME):
    return load_timestamp(fname)


def save_free_licenses_timestamp(timestamp=None, fname=FREE_LICENSES_TIMESTAMP_FNAME):
    if timestamp is None:
        timestamp = get_timestamp()
    return save_timestamp(timestamp, fname)


def get_wait_time(last_updated_timestamp=None):
    if last_updated_timestamp is None:
        last_updated_timestamp = load_last_updated_timestamp()
    return int(
        last_updated_timestamp + RATE_LIMIT_COOLDOWN_IN_SECONDS - get_timestamp(),
    )


def is_rate_limited(last_updated_timestamp=None):
    if last_updated_timestamp is None:
        last_updated_timestamp = load_last_updated_timestamp()
    return bool(get_wait_time(last_updated_timestamp) > 0)


def is_free_licenses_cache_stale(timestamp=None):
    if timestamp is None:
        timestamp = load_free_licenses_timestamp()
    return bool(timestamp + FREE_LICENSES_CACHE_TTL_IN_SECONDS - get_timestamp() <= 0)
