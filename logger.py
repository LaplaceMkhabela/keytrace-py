from pathlib import Path
from WindowKeyLogger import WindowKeyLogger

    
def main() -> None:
    logger = WindowKeyLogger(output_path=Path("key_events.json"))
    logger.run()

if __name__ == "__main__":
    main()