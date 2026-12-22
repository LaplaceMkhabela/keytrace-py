from pathlib import Path
import WindowKeyLogger

    
def main() -> None:
    logger = WindowKeyLogger(output_path=Path("key_events.json"))
    logger.run()