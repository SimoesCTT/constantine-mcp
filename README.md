<!-- mcp-name: io.github.SimoesCTT/constantine-mcp -->

# Constantine Robotics MCP (read-only)

Read-only fleet status and fault lookup for Constantine robotics. Never robot control: no motion, no actuation commands.

Free tier tools included. US$19/month Pro: hosted fleet dashboards/alerts — [Subscribe US$19/month Pro](https://buy.stripe.com/00w8wIbuT0dz2Fr1rlbbG0w) (Constantine https://payhip.com/b/A96nj)

Run: `python3 server.py` (stdio MCP, zero dependencies). Claude/Cursor config: command `python3`, args `["/path/to/constantine-mcp/server.py"]`.

By Americo Simoes / OLYSSIPO. Support amexsimoes@gmail.com

## Current original

This MCP wrapper tracks **Constantine 0.9.4-dev** (207 tests), including the Huber robust kernel that down-weights false loop closures instead of letting one bad closure drag the pose graph. It is **read-only by design**: fleet status and fault lookup (including `FALSE_LOOP_CLOSURE` and `LOOP_CLOSURE_DOWNWEIGHTED`) only — never robot control, no motion, no actuation commands.

Install: `pip install constantine-mcp` or `uvx constantine-mcp` (PyPI), or run `python3 server.py` from a clone. Stdio MCP, zero dependencies.
