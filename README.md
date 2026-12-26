# code-animations

Reusable Python code and Manim scenes for Assumptions of Physics videos.

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run
this command from the repository root:

```console
uv sync --locked
```

The `.python-version` file selects Python 3.13. uv creates `.venv`, installs the
dependencies recorded in `uv.lock`, and installs this project's `animations`
and `bloch` packages in editable mode. Source changes are available immediately
without reinstalling the project.

Keep `.python-version`, `pyproject.toml`, and `uv.lock` in version control.
The environment and generated media are ignored. When deliberately changing
dependencies, run `uv sync` and review the resulting lockfile changes.

## Visual Studio Code

1. Open the repository root as a folder and install the recommended Python
   extension.
2. Run `uv sync --locked` in the terminal if setup has not been completed.
3. Use **Python: Select Interpreter** and select this repository's `.venv`.
   On Windows the interpreter is `.venv/Scripts/python.exe`; on macOS and
   Linux it is `.venv/bin/python`.
4. Open the Testing view. If needed, run **Test: Refresh Tests**.

The workspace configures pytest, searches `tests`, and runs from the repository
root. The editor and terminal should use the same `.venv`; a separate environment
does not need to be created through VS Code.

The default interpreter setting points to the environment directory so that it
works across operating systems. VS Code remembers an interpreter selected
previously: changing the default does not replace that selection, so use
**Python: Select Interpreter** if it still points elsewhere.

The explicit `src` path in `python.analysis.extraPaths` supports completion and
navigation. Runtime imports use the installed project packages; pytest does not
need a separate `pythonpath` setting.

## Tests

Run the existing tests from the repository root:

```console
uv run --locked pytest
```

To check discovery without executing the tests:

```console
uv run --locked pytest --collect-only
```

To step through a test in VS Code, put a breakpoint on an executable line and
choose **Debug Test** from the Testing view. Use F10 to step over a line, F11 to
step into a function, and Shift+F11 to step out.

The test-debug configuration clears `PYTHONHOME` for the test process so that
Python uses the selected environment's standard library. On Windows, a global
uv Python launcher can otherwise pass its own library location into a test
running under another Python version, causing startup to fail and debugging
to time out.

## Rendering

Render the existing circle example at preview quality:

```console
uv run --locked manim render -ql src/animations/first.py CreateCircle --format=mp4
```

For a high-quality render:

```console
uv run --locked manim render -qh src/animations/first.py CreateCircle --format=mp4
```

Manim writes the videos under `media/`. Add `-p` if you want Manim to open the
finished video. Scenes that use `Tex` or `MathTex` also need a LaTeX installation;
the circle example does not.

## Source layout

- `src/bloch/`: reusable Bloch-state code.
- `src/animations/`: Manim scenes.
- `tests/`: tests for the shared code.

The build configuration includes both source packages while preserving imports
such as `from bloch.ball import BlochState`.
