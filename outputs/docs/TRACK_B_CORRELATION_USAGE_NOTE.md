# Track-B Correlation Plot Usage Note

This note is written by the structured submission notebook.

## What the Track-B correlation plots are
- They are correlation heatmaps built on the Track-B composition-only matminer descriptors.
- One heatmap shows the broader top-ranked descriptor block; the second heatmap focuses on the reduced selected feature set together with TC_300.

## How they are used
- They are used for redundancy diagnosis and for interpretation of how the selected composition descriptors move with TC_300.
- They support the Track-B interpretation tables and the separate correlation-filter diagnostic comparison.

## How they are not used
- They are not the primary feature-selection rule.
- Final Track-B selection still comes from grouped-CV feature-count tuning with SelectKBest(mutual_info_regression) and then reduced-track model comparison.
- The reason is that correlation alone can remove descriptors that still contribute useful nonlinear predictive signal.