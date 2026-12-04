#!/usr/bin/env python3
"""Combine calibrated VLA A, B, and C configuration Measurement Sets.

Run in a CASA-enabled Python environment: python combine.py
This script prepares and concatenates visibilities; it does not perform imaging.
"""

import os

# Set the OpenMP thread count before importing CASA.
os.environ['OMP_NUM_THREADS'] = '13'

from pathlib import Path
from tempfile import TemporaryDirectory
from casatasks import split, concat

# -----------------------------------------------------------------------------
# User configuration
# -----------------------------------------------------------------------------
TARGET = 'ngc5248_all'
OUTPUT_MS = Path('5248_all_tracks.ms')

# Specify each input MS and the column containing the desired visibilities.
# Use 'corrected' for calibrated CORRECTED_DATA, or 'data' if the calibrated
# visibilities are already stored in DATA (e.g., after a previous split).
MS_INFO = [
    {
        'config': 'C',
        'vis': '/arc/projects/LGLBS/hamid/ngc5248/21A-282.sb39685757.eb39903726.59374.989076412036/21A-282.sb39685757.eb39903726.59374.989076412036.ms',
        'datacolumn': 'corrected',
    },
    {
        'config': 'B',
        'vis': '/arc/projects/LGLBS/hamid/ngc5248/21A-282.sb40442060.eb40485336.59489.96255311342/21A-282.sb40442060.eb40485336.59489.96255311342.ms',
        'datacolumn': 'corrected',
    },
    {
        'config': 'A',
        'vis': '/arc/projects/LGLBS/hamid/ngc5248/21A-282.sb41510479.eb41755988.59679.38408174769/21A-282.sb41510479.eb41755988.59679.38408174769.ms',
        'datacolumn': 'corrected',
    },
]


def main():
    """Standardize input data columns and concatenate all configurations."""
    # Validate all inputs before creating any temporary data products.
    if not MS_INFO:
        raise ValueError('No input Measurement Sets specified.')
    for info in MS_INFO:
        if not Path(info['vis']).is_dir():
            raise FileNotFoundError(f"Input MS not found: {info['vis']}")
        if info['datacolumn'] not in ('data', 'corrected'):
            raise ValueError(f"Unsupported data column: {info['datacolumn']}")

    # Protect existing output data from accidental deletion or overwriting.
    if OUTPUT_MS.exists() or OUTPUT_MS.is_symlink():
        raise FileExistsError(f'Output already exists: {OUTPUT_MS}. Rename it or choose another output name.')
    OUTPUT_MS.parent.mkdir(parents=True, exist_ok=True)

    print(f'Combining VLA configurations for {TARGET}')
    for info in MS_INFO:
        print(f"  {info['config']}: {info['datacolumn'].upper()} column")

    # Keep temporary MSs in a unique directory beside the final output.
    # Only this script-created directory is removed automatically on exit.
    with TemporaryDirectory(prefix='combine_', dir=str(OUTPUT_MS.parent)) as workdir:
        temp_ms_list = []

        # STEP 1: Standardize the data columns.
        # CASA split writes the selected input column into DATA in the output MS.
        # Empty selections retain all fields, SPWs, scans, and antennas.
        # keepflags=True preserves fully flagged rows as well as flag information.
        # No time/channel averaging is requested.
        for i, info in enumerate(MS_INFO):
            temp_ms = Path(workdir) / f"temp_{i}_{info['config']}_{TARGET}.ms"
            print(f"Preparing {info['config']} configuration: {temp_ms}")
            result = split(
                vis=info['vis'],
                outputvis=str(temp_ms),
                datacolumn=info['datacolumn'],
                field='',
                spw='',
                keepflags=True,
                keepmms=False,
            )
            if result is False or not temp_ms.is_dir():
                raise RuntimeError(f'Split failed: {temp_ms}')
            temp_ms_list.append(str(temp_ms))

        # STEP 2: Concatenate the standardized MSs.
        # dirtol: direction tolerance for matching fields.
        # freqtol: use CASA's default frequency matching tolerance.
        # respectname=False: matching field names are not required for merging.
        # timesort=False: do not explicitly sort rows by time.
        # copypointing=True: retain pointing information.
        # No custom visibility-weight scaling is applied.
        print(f'Concatenating all configurations into {OUTPUT_MS}')
        result = concat(
            vis=temp_ms_list,
            concatvis=str(OUTPUT_MS),
            freqtol='',
            dirtol='1arcsec',
            respectname=False,
            timesort=False,
            copypointing=True,
        )
        if result is False or not OUTPUT_MS.is_dir():
            raise RuntimeError(f'Concatenation failed: {OUTPUT_MS}')

        # STEP 3: Temporary MSs are removed when leaving this context.
        # Original input MSs and the final concatenated MS are retained.
        print('Removing temporary Measurement Sets.')

    print(f'Completed successfully: {OUTPUT_MS}')
    print('The combined visibilities are stored in the DATA column.')


if __name__ == '__main__':
    main()
