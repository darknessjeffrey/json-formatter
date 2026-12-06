# json-formatter

## The problem
A JSON file is all on one line (or has a syntax error) and you cannot read it or find what is wrong with it.

## What it does
Validates a JSON file and prints it pretty-printed with indentation. If the JSON is invalid, it tells you the exact line and column of the error. With `--in-place` it rewrites the file formatted.

## Requirements
- Python 3.8+
- Standard library only

## Usage
```bash
python3 json-formatter.py <file> [--indent N] [--sort-keys] [--in-place]
```

## Examples
```bash
python3 json-formatter.py data.json
python3 json-formatter.py data.json --in-place
```

## Example output
```
{
  "name": "Sara",
  "age": 30
}
```

## License
MIT
