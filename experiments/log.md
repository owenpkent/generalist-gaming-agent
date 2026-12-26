# Run log

Newest first. Replays and raw runs stay on the machine that made them (`runs/` is gitignored).

## 2026-12-25: the body starts and restarts all four games

One minute per game, one run each, salt `e1-dev`. These are the games the body was built on, so this shows that
it works, not how well it will do on unseen games.

| Game | Organisers' template | Our body with Tryout |
|---|---|---|
| Off Line | 3 points | 32 points |
| Asteroid Capitalist | never left the menu | 520 dollars |
| Blarglike | 0 | 1, which still scores 0.000 |
| Cavebots | not scored | started and stayed in the game, not scored |

- **Fixed along the way:** the first version took about 5 seconds to notice a game over, and kept choosing
  Settings in the Cavebots menu. It now notices in about 2 seconds and goes back to whichever start led to action.
- **Next to fix:** in Off Line it lasts 3 to 6 seconds per attempt, because random steering leaves the line.
