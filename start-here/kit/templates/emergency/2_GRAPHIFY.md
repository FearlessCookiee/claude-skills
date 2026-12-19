# 2 · GRAPHIFY: map of the whole base folder

> **What this is:** Graphify turns the base folder into a map (a graph): what is connected to what, the main topics, where things are. Every Claude reads the map's report first instead of reading every file. This is what saves limits.
> **When to open:** Graphify, map, graph, GRAPH_REPORT, graph.html, update the map, "where is this", a new Claude doesn't know where to start.
> **Ready path:** 1) read `{{BASE}}/graphify-out/GRAPH_REPORT.md` (the summary in words) or open `graph.html` (the picture). 2) to refresh: section "Update" below. 3) broken: "History" below.

Free, open source (Apache-2.0), no account, no email, no telemetry.

## What the program is
- Official repo: github.com/Graphify-Labs/graphify. The PyPI package is **graphifyy** (two "y"). Other `graphify*` packages belong to other people: don't install them.
- Code is parsed locally on the computer. Text files (md, html, pdf, docx) are read by Claude: that part is paid from the Claude limit, once; later updates reread only changed files.
- Don't connect the paid cloud version or its remote MCP server: that sends the whole base to someone else's cloud.

## Install (Claude does it, after the user's yes)
Needs Python 3.11.5–3.14. If the computer's Python is older, install `uv` and let it bring its own Python:
```
python -m pip install --user uv
uv tool install --python 3.12 "graphifyy[pdf,office]"
graphify --version
```
Windows, Claude desktop app: if `uv` fails with `Missing expected target directory for Python minor version link`, the app's AppData is virtualised. Move uv's folders to the user's home first:
```
$env:UV_PYTHON_INSTALL_DIR="$HOME\.uv\python"
$env:UV_TOOL_DIR="$HOME\.uv\tools"
$env:UV_CACHE_DIR="$HOME\.uv\cache"
uv tool install --python 3.12 "graphifyy[pdf,office]"
```
Then copy `kit/templates/graphifyignore` to `{{BASE}}/.graphifyignore` (pictures, video, decks and secret-looking files are skipped).

## First map
In chat: "build the Graphify map of {{BASE}}". Claude reads the texts once (on a $20 plan: use the cheapest model and split the work into small batches; warn the user first how much limit it costs). Result in `{{BASE}}/graphify-out/`: `GRAPH_REPORT.md`, `graph.html`, `graph.json`.

## Update
- Weekly, or after big changes: "update the Graphify map of {{BASE}}". Only changed files are reread: cheap.
- Free, without AI (code only): `graphify update {{BASE}}`.
- If it refuses with "Refusing to overwrite" (new node ids after rereading), write with force and carry the old group names over.

## How to check it works
- `graphify --version` prints a version.
- `graph.html` opens in a browser with coloured groups. If the Claude built-in browser can't open a path with non-Latin letters, serve a copy with `python -m http.server` from a Latin-named folder.
- Ask the map without reading files: `graphify query "topic" --graph "{{BASE}}/graphify-out/graph.json"`.

## What not to touch
- No look-alike packages. No cloud version. No keys or passwords inside the base folder.

## History: what we tried, what didn't work, how we fixed it
- {{date}} · first install · …
