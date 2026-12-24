# Research Gap

## Stated by the base paper authors
1. Errors from the Stage 1 anomaly detector were not evaluated in the later stages.
2. Changes over time and across datasets were not tested.
3. Results depend on the quality of the classifier's uncertainty.

## Supported by other research
Not yet checked. We will add only sources that we have read.

## Our inference (not claimed by the authors)
- The paper does not clearly say whether preprocessing was fitted on training data only.
- A strict leakage-safe setup may give different results. This needs testing.

## What we propose to investigate
- Repeat leave-one-attack-out with preprocessing and thresholds fitted without test data.
- Measure the full pipeline, including Stage 1 errors.
- Test across datasets, using only features with the same meaning.
