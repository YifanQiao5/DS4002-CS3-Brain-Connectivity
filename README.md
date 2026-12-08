# Can a Brain Scan Spot Autism?

*A DS 4002 case study by Yifan Qiao, built from Project 3 (Group 8: Yifan Qiao and Emma).*

A news story claims an AI can flag autism from a six-minute brain scan. In this case study you test that kind of claim on real public data: 60 people from the Autism Brain Imaging Data Exchange (ABIDE), scanned at three different sites. You build a classifier from resting-state brain connectivity and then check whether the result holds up on a new site and after accounting for head motion.

**Start with `Hook.pdf`, then read `Rubric.pdf`.** The rubric lists everything you need to hand in.

## What is in this repository

```
DS4002-CS3-Brain-Connectivity/
├── README.md                  this file
├── Hook.pdf                   one-page introduction to the case study
├── Rubric.pdf                 task, deliverables and criteria
├── Data/
│   ├── README.md              where the data come from, license, ethics, data dictionary
│   ├── participants.csv       60 rows: subject_id, diagnosis, age, sex, site, mean_fd
│   ├── SHA256SUMS.txt         checksums to confirm the files are intact
│   └── timeseries/            60 files, one per person (time points x 200 brain regions)
├── Scripts/
│   ├── README.md              run order
│   ├── utils.py               shared paths, settings and the metric function
│   ├── 01_build_fc_features.py      checks the data and builds connectivity features (provided)
│   ├── 02_explore_data.py           cohort tables and exploratory figures (provided)
│   └── 03_starter_classification.py modeling and evaluation: YOUR WORK (TODOs inside)
├── Supplemental_Materials/
│   ├── README.md              what each reading is and why it is here
│   ├── Wikipedia_Resting_state_fMRI_explainer.pdf   background explainer
│   └── Abraham_2017_ABIDE_multisite_prediction.pdf  research article: autism prediction across sites
├── requirements.txt           Python packages
├── run_all.sh                 runs scripts 01 to 03 in order
└── LICENSE.md                 MIT license for the code (data keep their own license)
```

Scripts write everything to a new `Output/` folder (`features/`, `figures/`, `tables/`). It is not stored in the repository, because you can always rebuild it.

## Getting started

1. **Get the code.** `git clone https://github.com/YifanQiao5/DS4002-CS3-Brain-Connectivity.git`, or use *Code → Download ZIP* on GitHub. All data are included.
2. **Install Python 3.10 or newer**, then the packages, from the repository folder:
   ```bash
   python -m venv .venv
   source .venv/bin/activate          # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. **Build the features and look at the data:**
   ```bash
   python Scripts/01_build_fc_features.py
   python Scripts/02_explore_data.py
   ```
   Use `python3` if `python` is not found. Both scripts finish in under a minute.
4. **Open `Scripts/03_starter_classification.py`** and fill in the TODOs. The rubric explains what each part should produce.

## Background in two minutes

* **Resting-state fMRI** records brain activity while a person lies still and does nothing in particular.
* **Brain regions.** The brain is divided into 200 regions (the CC200 atlas). Each file in `Data/timeseries/` holds the activity of those 200 regions over time for one person.
* **Functional connectivity.** For each pair of regions we compute the correlation of their activity over time. 200 regions give 19,900 pairs, so each person becomes a row of 19,900 numbers.
* **The challenge.** 19,900 features and only 60 people. Without care, a model will memorize the training data and look far better than it is.
* **Site and motion.** The three sites used different scanners and settings, and people who move more in the scanner can show fake connectivity changes. Both can fool a model, which is why the rubric asks you to test for them.

## Software

Python 3 with `numpy`, `pandas`, `scipy`, `scikit-learn` and `matplotlib` (see `requirements.txt`). Works on Windows, macOS and Linux; all paths are relative to the repository folder.

## References

[1] A. Di Martino *et al.*, "The autism brain imaging data exchange: Towards a large-scale evaluation of the intrinsic brain architecture in autism," *Molecular Psychiatry*, vol. 19, no. 6, pp. 659–667, 2014, doi: 10.1038/mp.2013.78.

[2] Preprocessed Connectomes Project, "ABIDE Preprocessed." [Online]. Available: https://preprocessed-connectomes-project.github.io/abide/

[3] A. Abraham *et al.*, "Deriving reproducible biomarkers from multi-site resting-state data: An Autism-based example," *NeuroImage*, vol. 147, pp. 736–745, 2017, doi: 10.1016/j.neuroimage.2016.10.045.

[4] X. Li, "Resting-state fMRI: mapping the brain's functional connections," Donders Wonders blog, May 19, 2025. [Online]. Available: https://blog.donders.ru.nl/resting-state-fmri-mapping-the-brains-functional-connections/?lang=en

[5] R. C. Craddock, G. A. James, P. E. Holtzheimer, X. P. Hu, and H. S. Mayberg, "A whole brain fMRI atlas generated via spatially constrained spectral clustering," *Human Brain Mapping*, vol. 33, no. 8, pp. 1914–1928, 2012, doi: 10.1002/hbm.21333.

[6] J. D. Power, K. A. Barnes, A. Z. Snyder, B. L. Schlaggar, and S. E. Petersen, "Spurious but systematic correlations in functional connectivity MRI networks arise from subject motion," *NeuroImage*, vol. 59, no. 3, pp. 2142–2154, 2012, doi: 10.1016/j.neuroimage.2011.10.018.

[7] F. Pedregosa *et al.*, "Scikit-learn: Machine learning in Python," *Journal of Machine Learning Research*, vol. 12, pp. 2825–2830, 2011.

[8] Wikipedia contributors, "Resting state fMRI," *Wikipedia, The Free Encyclopedia*. [Online]. Available: https://en.wikipedia.org/wiki/Resting_state_fMRI
