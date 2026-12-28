"""Entry point: the shared body with the first stage of brain 4."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gga_agent.body import Body  # noqa: E402
from gga_agent.brains.watchers import Watchers  # noqa: E402


class Agent(Body):
    def __init__(self):
        super().__init__(Watchers())
