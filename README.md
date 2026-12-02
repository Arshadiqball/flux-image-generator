# Flux Image Generator

A Flux generation job. The size is a multiple of 128, starting at 512, and the prompt is required.

People look this up as `flux ai github` when they want source code they can run, read, and change.

## Features

- The prompt cannot be empty.
- Width and height are multiples of 128.
- Steps stay between 1 and 8.
- The seed is zero or greater.

## Quick start

```bash
python flux_image_generator.py
python test_flux_image_generator.py
```

## Example

```python
from flux_image_generator import job
print(job("a blue cup", 1024, 1024, 4, 7)["steps"])
```

## How it fits together

job() is the body you send to a Flux runtime. The weights stay on your machine.

## Limits

This checks the Flux job shape. It does not download the Flux model.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
