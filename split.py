"""Split a CASA Measurement Set into one Measurement Set per field.

Run in a CASA-enabled Python environment:
    python split.py
Or from within CASA:
    execfile('split.py')
"""

from pathlib import Path
import re

from casatools import table
from casatasks import split

# ----------------------------
# User configuration
# ----------------------------
INPUT_MS = Path('5248_all_tracks.ms')
# Use 'data' for the DATA column or 'corrected' for CORRECTED_DATA.
DATA_COLUMN = 'data'


def main():
    # Verify that the input Measurement Set exists.
    if not INPUT_MS.is_dir():
        raise FileNotFoundError(f'Measurement Set not found: {INPUT_MS}')

    # Read field names from the FIELD subtable. Row indices are field IDs.
    tb = table()
    tb.open(str(INPUT_MS / 'FIELD'))
    try:
        field_names = tb.getcol('NAME')
    finally:
        tb.close()

    print(f'Found {len(field_names)} fields:')
    for field_id, field_name in enumerate(field_names):
        print(f'  Field {field_id}: {field_name}')

    # Split each field separately, retaining flagged data and all SPWs.
    results = []
    for field_id, field_name in enumerate(field_names):
        # Sanitize field names for use in filenames. The field ID ensures
        # unique output names even when multiple fields share a name.
        clean_name = re.sub(r'[^A-Za-z0-9_.-]+', '_', str(field_name))
        output_ms = INPUT_MS.with_name(
            f'{INPUT_MS.stem}_{clean_name}_field{field_id}.ms'
        )

        # Protect existing outputs from accidental overwriting.
        if output_ms.exists():
            print(f'\nSkipping existing output: {output_ms}')
            results.append((output_ms, 'skipped (already exists)'))
            continue

        print(f'\nSplitting field {field_id} ({field_name}) -> {output_ms}')
        try:
            success = split(
                vis=str(INPUT_MS),
                outputvis=str(output_ms),
                field=str(field_id),
                datacolumn=DATA_COLUMN,
                keepflags=True,
            )
            # Check both the task result and the presence of the output.
            if success is False or not output_ms.is_dir():
                raise RuntimeError('CASA split did not produce a successful output')
            results.append((output_ms, 'completed'))
        except Exception as exc:
            # Continue with the remaining fields if one split fails.
            print(f'Error splitting field {field_id}: {exc}')
            results.append((output_ms, 'failed'))

    # Summarize all attempted splits.
    print('\nField splitting summary:')
    for output_ms, status in results:
        print(f'  {status}: {output_ms}')


if __name__ == '__main__':
    main()
