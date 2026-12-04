[![CASA](https://img.shields.io/badge/Software-CASA-blue)](https://casa.nrao.edu/)
[![VLA](https://img.shields.io/badge/VLA-S--band-orange)]()
[![PHANGS](https://img.shields.io/badge/Survey-PHANGS-green)](https://www.phangs.org/)
[![Frequency](https://img.shields.io/badge/Frequency-3%20GHz-blue)]()

# PHANGS VLA S-band Data Calibration and Imaging

**Calibration and imaging scripts for PHANGS VLA S-band (3 GHz) observations.**

## Data Calibration

We start by calibrating the raw VLA visibilities retrieved from the [NRAO Science Archive](https://data.nrao.edu/) using `casa_pipescript.py`.

### Running the Calibration

1. **Launch CASA with the pipeline enabled**
   ```bash
   casa --pipeline
   ```

2. **Execute the calibration script within CASA**
   ```python
   execfile('casa_pipescript.py')
   ```
