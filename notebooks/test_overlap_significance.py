from scipy import stats

# Observed: 38 of top 80 wards by borewell density are on the critical list
# Expected under random chance: 80/243 = ~32.9%
observed_successes = 38
n_trials = 80
baseline_rate = 80 / 243

# Binomial test: is 38/80 significantly different from the 32.9% baseline rate?
result = stats.binomtest(observed_successes, n_trials, baseline_rate, alternative='greater')

print(f"Baseline rate (critical wards / all wards): {baseline_rate*100:.1f}%")
print(f"Observed rate in top 80 by borewell density: {observed_successes/n_trials*100:.1f}%")
print(f"Binomial test p-value: {result.pvalue:.4f}")

if result.pvalue < 0.05:
    print("-> Significantly higher than chance: borewell density IS a meaningful")
    print("   (though imperfect) predictor of official critical-ward status.")
else:
    print("-> Not statistically distinguishable from random chance.")
