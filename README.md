<div align="center">

<img src="assets/flow.svg" alt="svg-spritekit workflow" width="100%">

# svg-spritekit

**Build a safe SVG symbol sprite from a folder of standalone icons without rasterizing them.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-8b9cfb)

</div>

## Why it exists

Build a safe SVG symbol sprite from a folder of standalone icons without rasterizing them. It is designed for local workflows: input stays on your machine, and output is easy to inspect or pass to another program.

## Features

- Combines standalone icons into one SVG symbol sprite.
- Prefixes IDs so gradients and clip paths do not collide.
- Removes scripts, foreignObject, event handlers and external references.
- Preserves vector paths, viewBox geometry and local fragments.

## Quick start

Python 3.10 or newer. No third-party packages are required.

```bash
python3 main.py ./icons --output sprite.svg
```

Run `python3 main.py --help` for the complete command reference.

## Tests

```bash
python3 -m unittest discover -s tests -v
python3 main.py --self-test
```

## Project layout

- `main.py` — command-line application.
- `tests/test_main.py` — regression tests using temporary data.
- `assets/flow.svg` — animated workflow graphic.
- `LICENSE` — MIT.

## Contributing

Include a small reproducible fixture with bug reports. Keep changes focused and run the test suite before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
