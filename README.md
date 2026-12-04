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

The additional QA products are copied to the `products/` directory. The spectral window definitions are saved in the working directory.

**Note:** The VLA calibration pipeline must have completed, including the `hifv_exportdata` task, before running the QA script.

## 3. Interactive QA Plots

After generating the additional QA products, we switch to a standard Python environment (outside CASA) to create interactive diagnostic plots using [QAPlotter](https://github.com/LocalGroup-VLALegacy/QAPlotter).

### Setup

1. **Clone and install QAPlotter**
   ```bash
   git clone https://github.com/LocalGroup-VLALegacy/QAPlotter.git
   cd QAPlotter
   pip install .
   ```

2. **Generate interactive QA plots**

   Return to the directory where the original pipeline was run and execute the following in Python:

   ```python
   import sys
   import qaplotter

   sys.path += ['/path/to/ReductionPipeline/']

   qaplotter.make_all_plots(msname='MS_name.ms')
   ```

   Replace `MS_name.ms` with the name of the calibrated Measurement Set and `/path/to/ReductionPipeline/` with the actual repository path.

### Example

```python
import sys
import qaplotter

sys.path += ['/arc/home/hhassani/ReductionPipeline/ReductionPipeline-main']

qaplotter.make_all_plots(
    msname='21A-282.sb39682506.eb39997550.59415.81620832176.ms'
)
```

### Viewing the QA Weblog

This should run to completion and generate a set of HTML pages. Open the generated `index.html` file in a web browser to access the interactive QA plots and diagnostic products.

You may need to rename the `pipeline-XXXX` directory to `weblog` for the original CASA pipeline weblog to be properly embedded with the additional QA products.

These interactive plots provide an expanded QA weblog for inspecting calibration solutions, visibility data, and other diagnostic products generated in the previous step.

## 4. Manual Flagging and Recalibration

Based on the inspection of the pipeline weblog and interactive QA plots, we identify problematic spectral windows (SPWs), antennas, scans, or time ranges that require additional flagging.

Manual flagging commands can be specified in a plain text file named `flag.txt`, using the CASA flagging syntax.

### Example

To flag the entire spectral window 31, add the following line to `flag.txt`:

```python
mode='manual' spw='31'
```

Additional flagging commands can be included, with one command per line.

To restrict flagging to a specific calibrator:

```python
mode='manual' spw='31' field='CALIBRATOR_NAME'
```

Replace `CALIBRATOR_NAME` with the corresponding calibrator field name.

### Applying the Flags

The flagging commands can be applied within CASA using:

```python
flagdata(vis='MS_name.ms', mode='list', inpfile='flag.txt')
```

If the additional flagging affects calibrator data, the calibration should be repeated with these flags applied before deriving the calibration solutions.

After recalibration, repeat the QA and interactive plotting steps to verify the quality of the updated calibration.
