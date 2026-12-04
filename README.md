[![CASA](https://img.shields.io/badge/Software-CASA-blue)](https://casa.nrao.edu/)
[![VLA](https://img.shields.io/badge/VLA-S--band-orange)]()
[![PHANGS](https://img.shields.io/badge/Survey-PHANGS-green)](https://www.phangs.org/)
[![Frequency](https://img.shields.io/badge/Frequency-3%20GHz-blue)]()

# PHANGS VLA S-band Data Calibration and Imaging

**Calibration and imaging scripts for PHANGS VLA S-band (3 GHz) observations.**

## 1. Data Calibration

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

## 2. Quality Assurance (QA)

After calibration, we run `sband_continuum_qa.py` to generate additional quality assurance (QA) products and assess the quality of the calibrated visibilities.

### Running the QA Script

```bash
casa --pipeline -c sband_continuum_qa.py MS_name.ms
```

Replace `MS_name.ms` with the name of the calibrated Measurement Set.

### QA Products

- **Quicklook continuum images** for inspecting target emission and identifying potential radio frequency interference (RFI).
- **Calibration tables** for inspecting calibration solutions.
- **Scan-level QA tables** exported in ECSV format.
- **UV residual plots** for identifying unmodeled calibrator source structure.
- **Spectral window definitions** saved in `spw_definitions.npy`.

The additional QA products are stored in the `products/` directory.

**Requirements:** The VLA calibration pipeline must have completed, including the `hifv_exportdata` task. The `lband_pipeline` package must also be installed.
