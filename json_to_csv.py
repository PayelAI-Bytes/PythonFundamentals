import json
import csv
import sys
from pathlib import Path

def json_to_csv(infile: Path, outfile: Path):
    with infile.open('r', encoding='utf-8') as f:
        data = json.load(f)

    if isinstance(data, dict):
        # single object -> make it a list
        data = [data]

    if not isinstance(data, list):
        raise ValueError('JSON must be an object or an array of objects')

    # collect fieldnames from all objects
    fieldnames = set()
    for item in data:
        if isinstance(item, dict):
            fieldnames.update(item.keys())
        else:
            raise ValueError('All items in the JSON array must be objects')

    fieldnames = sorted(fieldnames)

    with outfile.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for item in data:
            writer.writerow({k: item.get(k, '') for k in fieldnames})


def main(argv):
    if len(argv) < 2:
        print('Usage: python json_to_csv.py input.json [output.csv]')
        return 1

    infile = Path(argv[1])
    outfile = Path(argv[2]) if len(argv) > 2 else infile.with_suffix('.csv')

    if not infile.exists():
        print(f'Input file not found: {infile}')
        return 2

    try:
        json_to_csv(infile, outfile)
    except Exception as e:
        print('Error:', e)
        return 3

    print(f'Wrote CSV: {outfile}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
