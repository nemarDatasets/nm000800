# Review packet: figshare_28188143

- cid: figshare:28188143 | family: table | census format: generic:csv; generic:txt | device: unknown | licence: CC-BY-4.0 | census hours 11.55 | census participants 10
- BIDS tree: <WORK_DIR>
- converter snapshot: <WORK_DIR> (commit c23d9f42a1)
- dataset config: <WORK_DIR>

## Gate report
```json
{
 "id": "figshare_28188143",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 301,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 200,
   "warning:JSON_KEY_RECOMMENDED": 91,
   "warning:EVENTS_TSV_MISSING": 10
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 10,
  "ok": 10,
  "data_exact": 10,
  "n_times_ok": 10,
  "time_equal": 10,
  "mne_ok": 10
 },
 "events": {
  "expected": 0,
  "tsv": 0,
  "src_stim_rows": 0,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 55,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 55,
 "bytes": 166742708,
 "subjects": 10,
 "hours": 11.561,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 10, 'duplicates_by_fingerprint': 0}; selected 10; ok 10; fail 0; subjects 10 (census measured 10); hours 11.561; subject rules {'regex': 10}
- errors: 0
- first and last recordings (of 10):
  - {"bids": "sub-10/nirs/sub-10_task-cognitivefatigue_nirs.snirf", "n_times_src": 435227, "n_times_out": 435227, "n_ch_src": 4, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 100.0, "duration_s": 4352.27, "pos_dim": 0, "mne_ok": true, "notes": ["source/detector of each column as stated by the release (dataset config)", "time = sample index / 100 Hz (figshare 28188143 description ('2. Cognitive Fatigue'): \"the participants' physiological signals were monitored using two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz\"; same in the dataset paper (Sensors 2022, 10.3390/s22114010, PMC9183003): \"two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz and a resolution of 16 bits\")"], "types": {"NIRSCWAMPLITUDE": 4}}
  - {"bids": "sub-01/nirs/sub-01_task-cognitivefatigue_nirs.snirf", "n_times_src": 441566, "n_times_out": 441566, "n_ch_src": 4, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 100.0, "duration_s": 4415.66, "pos_dim": 0, "mne_ok": true, "notes": ["source/detector of each column as stated by the release (dataset config)", "time = sample index / 100 Hz (figshare 28188143 description ('2. Cognitive Fatigue'): \"the participants' physiological signals were monitored using two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz\"; same in the dataset paper (Sensors 2022, 10.3390/s22114010, PMC9183003): \"two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz and a resolution of 16 bits\")"], "types": {"NIRSCWAMPLITUDE": 4}}
  - {"bids": "sub-02/nirs/sub-02_task-cognitivefatigue_nirs.snirf", "n_times_src": 435599, "n_times_out": 435599, "n_ch_src": 4, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 100.0, "duration_s": 4355.99, "pos_dim": 0, "mne_ok": true, "notes": ["source/detector of each column as stated by the release (dataset config)", "time = sample index / 100 Hz (figshare 28188143 description ('2. Cognitive Fatigue'): \"the participants' physiological signals were monitored using two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz\"; same in the dataset paper (Sensors 2022, 10.3390/s22114010, PMC9183003): \"two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz and a resolution of 16 bits\")"], "types": {"NIRSCWAMPLITUDE": 4}}
  - {"bids": "sub-08/nirs/sub-08_task-cognitivefatigue_nirs.snirf", "n_times_src": 368559, "n_times_out": 368559, "n_ch_src": 4, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 100.0, "duration_s": 3685.59, "pos_dim": 0, "mne_ok": true, "notes": ["source/detector of each column as stated by the release (dataset config)", "time = sample index / 100 Hz (figshare 28188143 description ('2. Cognitive Fatigue'): \"the participants' physiological signals were monitored using two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz\"; same in the dataset paper (Sensors 2022, 10.3390/s22114010, PMC9183003): \"two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz and a resolution of 16 bits\")"], "types": {"NIRSCWAMPLITUDE": 4}}
  - {"bids": "sub-09/nirs/sub-09_task-cognitivefatigue_nirs.snirf", "n_times_src": 425288, "n_times_out": 425288, "n_ch_src": 4, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 100.0, "duration_s": 4252.88, "pos_dim": 0, "mne_ok": true, "notes": ["source/detector of each column as stated by the release (dataset config)", "time = sample index / 100 Hz (figshare 28188143 description ('2. Cognitive Fatigue'): \"the participants' physiological signals were monitored using two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz\"; same in the dataset paper (Sensors 2022, 10.3390/s22114010, PMC9183003): \"two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz and a resolution of 16 bits\")"], "types": {"NIRSCWAMPLITUDE": 4}}
- aggregates over recordings: {'data_exact': 10, 'time_equal': 10, 'mne_ok': 10, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 10, 'events_from_reader_stim': 10}

## Tree (top level + first subject; tree total 55 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-01/nirs/sub-01_task-cognitivefatigue_nirs.json
- sub-01/nirs/sub-01_task-cognitivefatigue_channels.tsv
- sub-01/nirs/sub-01_task-cognitivefatigue_nirs.snirf
- sub-01/nirs/sub-01_coordsystem.json
- sub-01/nirs/sub-01_optodes.tsv

## dataset_description.json
```
{
  "Name": "Cognitive Fatigue (fNIRS)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Varandas, Rui",
    "Silveira, Inês",
    "Gamboa, Hugo"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.6084/m9.figshare.28188143.v3",
    "https://figshare.com/articles/dataset/Cognitive_Fatigue/28188143",
    "https://doi.org/10.1016/j.cmpb.2025.108863"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "c23d9f42a1",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.6084/m9.figshare.28188143.v3",
      "URL": "https://figshare.com/articles/dataset/Cognitive_Fatigue/28188143"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.1016/j.cmpb.2025.108863)."
}

```
## participants.tsv
```
participant_id
sub-01
sub-02
sub-03
sub-04
sub-05
sub-06
sub-07
sub-08
sub-09
sub-10

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# Cognitive Fatigue (fNIRS)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

2. Cognitive Fatigue While executing the proposed tasks, the participants’ physiological signals were monitored using two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz a resolution of 16 bits (24 bits in the case of fNIRS). Six different [...]

## Source

- Repository: figshare (figshare:28188143)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.28188143.v3
- URL: https://figshare.com/articles/dataset/Cognitive_Fatigue/28188143
- Creators (repository metadata): Varandas, Rui; Silveira, Inês; Gamboa, Hugo
- Publication year: 2025
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.1016/j.cmpb.2025.108863 (Cognitive Lab: A dataset of biosignals and HCI features for cognitive process investigation) [paper link (confirmed, repo;title)]

## Contents of this copy

- Recordings converted: 10 of 10 selected (table files in the release); subjects: 10; total duration: 11.561 h.
- fNIRS recording files found by the census, by format: {'table': 10}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'csv': 31, 'ds_store': 1}. They stay available from the source repository.
- Tasks (BIDS task labels): cognitivefatigue.
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 40}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 10 converted subjects. No per-subject demographic table was found in the release, so only participant_id is given.
- Census value, age range: 22-48 years (source: metadata/paper text).
- Census value, sex split: 4 F (source: metadata/paper text).

## Conversion

- signal tables were written to SNIRF 1.1. Raw light-intensity columns became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged. Source/detector indices of each column are the transmitter/receiver pairs stated by the release; no positions are stored (optodes n/a).
- PLUX biosignalsplux fNIRS export: space-separated text, header 'Timestamp fNIRS_red_AF7 fNIRS_infrared_AF7 fNIRS_red_AF8 fNIRS_infrared_AF8', one row per sample at 100 Hz; raw red (660 nm) and infrared (860 nm) light intensity of two sensors (AF7, AF8).
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 10 of 10 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: source/detector of each column as stated by the release (dataset config); time = sample index / 100 Hz (figshare 28188143 description ('2. Cognitive Fatigue'): "the participants' physiological signals were monitored using two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz"; same in the dataset paper (Sensors 2022, 10.3390/s22114010, PMC9183003): "two biosignalsplux devices from PLUX Wireless Biosignals, Lisbon, Portugal, with a sampling frequency of 100 Hz and a resolution of 16 bits").

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (e) none.

## Events

- 0 events over all runs.
- The fNIRS files of this release carry no event markers.

## Known gaps

- Timestamp column is host Unix epoch time with repeated values; not used as the time vector (time = sample index / 100 Hz) and not converted (it encodes recording dates).
- signal unit not stated -> n/a.
- wavelength conflict to note: the paper states 660/860 nm and the 2021 PLUX biosignalsplux fNIRS datasheet (support.pluxbiosignals.com/wp-content/uploads/2021/10/biosignalsplux-FNIRS-Datasheet.pdf) lists red 660 nm / infrared 860 nm, but the current PLUX product page lists infrared 950 nm and 24-bit, and the figshare description says '24 bits in the case of fNIRS'; the dataset's own paper value (660/860) is used.
- description places the sensors 'around F7 and F8' while the columns say AF7/AF8; column labels kept.
- events: task timing is in D2_S<k>_PB.txt / PB_description.json (push-button), not mapped; other modalities (EEG, ECG, EDA, RIP, ACC, keyboard/mouse) not converted.
- no probe geometry beyond the two site labels.


```
## sample sub-01/nirs/sub-01_task-cognitivefatigue_nirs.json
```
{
  "TaskName": "cognitivefatigue",
  "SamplingFrequency": 100.0,
  "NIRSChannelCount": 4,
  "NIRSSourceOptodeCount": 2,
  "NIRSDetectorOptodeCount": 2,
  "RecordingDuration": 4415.66,
  "RecordingType": "continuous"
}

```
## sample sub-01/nirs/sub-01_task-cognitivefatigue_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 660	NIRSCWAMPLITUDE	S1	D1	660.0	n/a	good
S1_D1 860	NIRSCWAMPLITUDE	S1	D1	860.0	n/a	good
S2_D2 660	NIRSCWAMPLITUDE	S2	D2	660.0	n/a	good
S2_D2 860	NIRSCWAMPLITUDE	S2	D2	860.0	n/a	good

```
## sample sub-01/nirs/sub-01_task-cognitivefatigue_events.tsv
```

```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a
D2	detector	n/a	n/a	n/a	n/a	n/a	n/a

```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
