"""Entry point: the shared body with brain 3, the skill library and a model that reads the score."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gga_agent.body import Body  # noqa: E402
from gga_agent.brains.thinker import Thinker  # noqa: E402


class Agent(Body):
    def __init__(self):
        super().__init__(Thinker())
