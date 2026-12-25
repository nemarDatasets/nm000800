# Cognitive Fatigue (Varandas et al., 2025)

The original source files (sourcedata/) are not part of this NEMAR copy: they were removed on 2026-12-25. Statements below about sourcedata/ describe earlier versions.

[![Paper DOI](https://img.shields.io/badge/Paper%20DOI-10.1016%2Fj.cmpb.2025.108863-blue)](https://doi.org/10.1016/j.cmpb.2025.108863)

BIDS-NIRS conversion of a public fNIRS data release (BIDS 1.10, SNIRF). Please cite the original release.

## Original description (repository metadata, shortened)

2. Cognitive Fatigue While executing the proposed tasks, the participants’ physiological signals were monitored using two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz a resolution of 16 bits (24 bits in the case of fNIRS). Six different [...]


## Citation and contact

Varandas, Rui, Silveira, Inês, Gamboa, Hugo. "Cognitive Fatigue". https://figshare.com/articles/dataset/Cognitive_Fatigue/28188143. This deposit is a converted from upstream recordings BIDS conversion of that release.

## Source

- Repository: figshare (figshare:28188143)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.28188143.v3
- URL: https://figshare.com/articles/dataset/Cognitive_Fatigue/28188143
- Creators (repository metadata): Varandas, Rui; Silveira, Inês; Gamboa, Hugo
- Publication year: 2025
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.1016/j.cmpb.2025.108863 (Cognitive Lab: A dataset of biosignals and HCI features for cognitive process investigation) [paper link (confirmed, repo;title)]


## Licence and ethics status (2026-12-02)

- Licence recorded for this deposit: CC-BY-4.0, matching the open licence stated by the source repository.
- Ethics approvals recorded in dataset_description.json: "The study was conducted according to the guidelines of the Declaration of Helsinki, and approved by the Ethics Committee of NOVA University of Lisbon (approved on the 7 June 2021)." (Varandas et al., "Automatic Cognitive Fatigue Detection Using Wearable fNIRS and Machine Learning", Sensors 2022, doi:10.3390/s22114010, Institutional Review Board Statement).


## At a glance

- 10 participant(s); 10 SNIRF recording(s); task(s): cognitivefatigue; device (sidecar): PLUX Wireless Biosignals biosignalsplux (wearable 2-channel fNIRS sensor); sampling 100.0 Hz (conversion is converted from upstream recordings; details in Conversion below).

## Contents of this copy

- Recordings converted: 10 of 10 selected (table files in the release); subjects: 10; total duration: 11.561 h.
- fNIRS recording files found by the census, by format: {'table': 10}. Only the table files were converted.
- Other files in the release were not converted and remain documented in the source inventory.
- Tasks (BIDS task labels): cognitivefatigue.
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 40}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 10 converted subjects with columns participant_id, age (years), and sex (F/M), copied unchanged from the source release participant metadata (no additional columns were transformed or withheld).
- Census value, age range: 22-48 years (source: metadata/paper text).
- Census value, sex split: 4 F (source: metadata/paper text).

## Conversion

- signal tables were written to SNIRF 1.1. Raw light-intensity columns became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged. Source/detector indices of each column are the transmitter/receiver pairs stated by the release; no positions are stored (optodes n/a).
- PLUX biosignalsplux fNIRS export: space-separated text, header 'Timestamp fNIRS_red_AF7 fNIRS_infrared_AF7 fNIRS_red_AF8 fNIRS_infrared_AF8', one row per sample at 100 Hz; raw red (660 nm) and infrared (860 nm) light intensity of two sensors (AF7, AF8).
- Subject labels: the source codes are the folder or file codes of the public release; no source-code to BIDS-label crosswalk is included in this deposit.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- Notes from the readers: source/detector of each column as stated by the release (dataset config); time = sample index / 100 Hz (figshare 28188143 description ('2. Cognitive Fatigue'): "the participants' physiological signals were monitored using two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz"; same in the dataset paper (Sensors 2022, 10.3390/s22114010, PMC9183003): "two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz and a resolution of 16 bits").

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (e) none.

## Events

- 0 events over all runs.
- The fNIRS files of this release carry no event markers.

## Known gaps

- Timestamp column is host Unix epoch time with repeated values; not used as the time vector (time = sample index / 100 Hz) and not converted (it encodes recording dates). The original fNIRS text files in sourcedata/ still contain this column.
- signal unit not stated -> n/a.
- wavelength conflict to note: the paper states 660/860 nm and the 2021 PLUX biosignalsplux fNIRS datasheet (support.pluxbiosignals.com/wp-content/uploads/2021/10/biosignalsplux-FNIRS-Datasheet.pdf) lists red 660 nm / infrared 860 nm, but the current PLUX product page lists infrared 950 nm and 24-bit, and the figshare description says '24 bits in the case of fNIRS'; the dataset's own paper value (660/860) is used.
- description places the sensors 'around F7 and F8' while the columns say AF7/AF8; column labels kept.
- events: task timing is in D2_S<k>_PB.txt / PB_description.json (push-button), not mapped; other modalities (EEG, ECG, EDA, RIP, ACC, keyboard/mouse) not converted.
- no probe geometry beyond the two site labels.

## Source data, code and quality checks (version 1.0.1)

- sourcedata/figshare_28188143/: the original release files exactly as downloaded (see sourcedata/README for origin, retrieval date, checksums, licence and the files left out by the privacy screen).
- code/: the conversion code and inputs used for this copy, run.sh to reproduce it from sourcedata/, review and gate reports.
- code/processing/: one-command fNIRS processing (`python code/processing/fnirs_pipeline.py --config code/processing/config.py`), see code/processing/README.
- code/qc/: unit check OK; channel layout CONSISTENT, 2 outlier recordings.
- Paper (not included as PDF: licence/availability): https://doi.org/10.1016/j.cmpb.2025.108863

## Paper and verification

- Paper: Inês Silveira (first author) (2025). Cognitive Lab: A dataset of biosignals and HCI features for cognitive process investigation. Computer Methods and Programs in Biomedicine. https://doi.org/10.1016/j.cmpb.2025.108863
- Association with this dataset: confirmed (data statement: data descriptor of the Cognitive Lab datasets; deposit cites its DOI; the figshare record repeats its D2 text / deposit ReferencesAndLinks doi:1 [...]; N: 10 participants (D2) / deposit 10 sub-* folders; task: ECG lesson, Corsi block-tapping and concentration tasks inducing cognitive fatigue / deposit TaskName cognitivefatigue; device: biosignalsplux (PLUX) 2-channel fNIRS, 660/860 nm, 100 Hz, 2 cm / deposit 100 Hz, 660/860 nominal, 2 src, 2 det, 2 pairs; authors: Silveira I., Varandas R., Gamboa H. et al. (CMPB 2025); Varandas R. et al. (Sensors 2022) / deposit Authors: Varandas, Rui; Silveira, Ines; Gamboa, Hug [...]).
- Checked against this deposit at commit 2973f2b081fc (match in code/paper_match/match.json; every fact with deposit value, paper value, verdict, quote and source/page in code/paper_match/MATCH.md).
- No copy of the paper in this deposit: the licence of the available copy (tdm-only) does not allow redistribution; citation and short quotes only.
- Agrees (4): device.sampling_rate_hz (100); device.wavelengths_nm (660, 860); placement.n_channels (2); participants.n (10).
- Filled in from the paper (3): Manufacturer = PLUX Wireless Biosignals in *_nirs.json (10 files) (doi:10.3390/s22114010, 3. Materials and Methods > 3.1. Data Acquisition, paragraph 25); ManufacturersModelName = biosignalsplux (wearable 2-channel fNIRS sensor) in *_nirs.json (10 files) (doi:10.3390/s22114010, 3. Materials and Methods > 3.1. Data Acquisition, paragraph 25); NIRSPlacementScheme = montage relative to the 10-20 system, with reference to F7, F8, over dorsolateral prefrontal cortex (see README) in *_nirs.json (10 files) (doi:10.3390/s22114010, 3. Materials and Methods > 3.1. Data Acquisition, paragraph 26; rule: descriptive).
- Stated by the paper, not in the BIDS metadata of this deposit (documented in MATCH.md, not written into data or participant files) (7): placement.sd_distance_mm (20); placement.regions (dorsolateral prefrontal cortex); participants.age_mean (28.2); participants.age_sd (7.6); participants.age_range (22, 48); participants.age_unit (years); participants.population (adults).
- Disagrees (0): nothing.
- Ethics: the verbatim Institutional Review Board Statement from Varandas et al. (doi:10.3390/s22114010) is recorded in dataset_description.json EthicsApprovals.

## Known issues

- Raw light intensity as released contains zero or negative samples in 3 of 10 runs (11 of 40 channel recordings; 0.11% of all samples; OmniNIRS deposit check, 2026-11-12). Light intensity is positive, so these are dark or disconnected channels, or values from which the device or export subtracted an offset; the release does not say which. The values are kept as released, so a logarithmic optical-density conversion is undefined for these samples.
## SNIRF container notes
- Optode positions are stored as NaN in the SNIRF probe: the conversion kept only positions stored inside the original recording files, and these carried none (earlier versions of these files held zeros, which are not positions). Positions kept elsewhere in the original release (for example probe or layout files) may still be recovered.
- All 10 files open with `mne.io.read_raw_snirf` (MNE-Python 1.13.2) and pass the pysnirf2 validator; the data arrays are identical to the previous version.


## Directory layout

- `sub-01/` .. `sub-10/` (`10` subjects): Each subject directory contains `nirs/` with `1` run (`10` SNIRF recordings total), `4` channels per recording (`4` channels per run; `40` channels across all runs), sampled at `100 Hz`, plus `*_nirs.json`, `*_channels.tsv`, `*_events.tsv`, `*_optodes.tsv`, and `*_coordsystem.json`.
- `participants.tsv`, `participants.json`: Participant demographics (`participant_id`, `age`, `sex`) for all `10` subjects.
- `derivatives/neuralreport/`: 4-file NeuralReport QC summary.
- `sourcedata/`: Source release files, manifest, and licence notes.
- `code/`: Conversion scripts and QC outputs.
- `LICENSE`: Official CC-BY-4.0 licence text.
- `dataset_description.json`, `CHANGES`, `README.md`: Root BIDS metadata.


## Sourcedata contents

- `sourcedata/` contains 135 files (`sourcedata/figshare_28188143/` raw multimodal text/CSV/JSON files for all 10 participants, plus `sourcedata/README` and `sourcedata/LICENCE-source.txt`) preserved alongside the BIDS-NIRS recordings.
