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

After calibration, we run `sband_continuum_qa.py` to generate additional quality assurance (QA) products and assess the quality of the calibrated visibilities using routines from the [LocalGroup-VLALegacy ReductionPipeline](https://github.com/LocalGroup-VLALegacy/ReductionPipeline/).

### Setup

1. **Clone the ReductionPipeline repository**
   ```bash
   git clone https://github.com/LocalGroup-VLALegacy/ReductionPipeline.git
   ```

2. **Add the repository to the CASA Python path**

   Add the following lines to `~/.casa/config.py`:
   ```python
   import sys
   sys.path += ['/path/to/ReductionPipeline/']
   ```
   Replace `/path/to/ReductionPipeline/` with the actual path to the cloned repository.

### Running the QA Script

```bash
casa --pipeline -c sband_continuum_qa.py MS_name.ms
```

Replace `MS_name.ms` with the name of the calibrated Measurement Set.

### QA Products

- **Quicklook continuum images** — dirty images for inspecting target emission and identifying potential radio frequency interference (RFI).
- **Calibration tables** — calibration solutions exported as text files for detailed inspection.
- **Scan-level QA tables** — diagnostic data exported in ECSV format.
- **UV residual plots** — diagnostics for identifying unmodeled calibrator source structure.
- **Spectral window definitions** — continuum SPW mapping saved in `spw_definitions.npy`.

The additional QA products are copied to the `products/` directory.

**Note:** The VLA calibration pipeline must have completed, including the `hifv_exportdata` task, before running the QA script.
