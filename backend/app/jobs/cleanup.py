import logging
import time

logger = logging.getLogger(__name__)
INTERVAL_SECONDS = 300


def run_cleanup() -> int:
    return 0


def main():
    logging.basicConfig(level=logging.INFO)

    while True:
        try:
            count = run_cleanup()
            logger.info("片付けました: %d 件", count)
        except Exception:
            logger.exception("片付けに失敗しました")
        time.sleep(INTERVAL_SECONDS)


if __name__ == "__main__":
    main()
