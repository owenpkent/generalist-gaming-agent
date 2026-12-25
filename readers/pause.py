"""Stand-ins for the organisers' withheld in-game pause policy.

gga/browser.py imports these two names for any game with a reader. We apply no pause
policy locally, so a game's own pause key still works here and may not in the evaluation.
"""


def without_pause(reader):
    return reader


def pause_input_script(game_id):
    return None
