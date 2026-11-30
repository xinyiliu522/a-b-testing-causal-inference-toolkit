"""
A/B Testing & Causal Inference Toolkit

Assembled from your step-by-step solutions.
"""

import numpy as np

# Step 1 - standard_normal_cdf
import math
import numpy as np
from math import erf
import scipy.special as sp

def standard_normal_cdf(z):
    # TODO: return P(Z <= z) for a standard normal Z, supporting float or numpy array input
    
    return 0.5*(1+sp.erf(z/np.sqrt(2)))

# Step 2 - standard_normal_ppf
import math

def standard_normal_ppf(p):
    """Return z such that Phi(z) = p for p in (0, 1)."""
    # TODO: implement a rational approximation to the inverse standard normal CDF
    return sp.erfinv(2*p-1)*np.sqrt(2)

# Step 3 - pooled_proportion
def pooled_proportion(successes_a, total_a, successes_b, total_b):
    # TODO: Compute the pooled success proportion across two groups for the null of equal rates.
    return (successes_a + successes_b)/(total_a+total_b)

# Step 4 - pooled_standard_error
import math

def pooled_standard_error(pooled_p, total_a, total_b):
    """Standard error of the difference in two proportions under the pooled null."""
    # TODO: compute sqrt( p*(1-p) * (1/n_a + 1/n_b) ) using the pooled proportion.
    return math.sqrt(pooled_p*(1-pooled_p)*(1/total_a + 1/total_b))

# Step 5 - two_proportion_z_statistic
def two_proportion_z_statistic(p_a, p_b, pooled_se):
    # TODO: return the z-statistic for a two-proportion test using p_b - p_a and pooled_se
    return ((p_b - p_a)/pooled_se)

# Step 6 - two_sided_p_value
def two_sided_p_value(z):
    # TODO: convert a z-statistic into a two-sided p-value under the standard normal
    abs_z =  abs(z)
    p = 2*(1-standard_normal_cdf(abs_z))

    return p

# Step 7 - unpooled_standard_error
def unpooled_standard_error(successes_a, total_a, successes_b, total_b):
    # TODO: return the unpooled SE of the difference between two sample proportions.
    p_a = successes_a/total_a
    p_b = successes_b/total_b
    return math.sqrt((p_a*(1-p_a)/total_a)+ (p_b*(1-p_b)/total_b))

# Step 8 - confidence_interval_from_se
def confidence_interval_from_se(point_estimate, standard_error, confidence_level):
    # TODO: build a two-sided normal-approximation CI (lower, upper) from estimate and SE
    p = (1+confidence_level)/2
    z = standard_normal_ppf(p)
    CI_upper = point_estimate + standard_error*z
    CI_lower = point_estimate - standard_error*z
    return((CI_lower, CI_upper))

# Step 9 - required_sample_size_per_variant
import math

def required_sample_size_per_variant(baseline_rate, minimum_detectable_effect, alpha, power):
    # TODO: return the minimum per-variant sample size for a two-proportion z-test at given alpha and power.
    p1 = baseline_rate
    MDE = minimum_detectable_effect

    p2 = p1 + MDE
    pbar = (p1+p2)/2
    z_alpha = standard_normal_ppf(1-alpha/2)
    z_beta = standard_normal_ppf(power)
    n = (z_alpha*(math.sqrt(2*pbar*(1-pbar)))+z_beta*math.sqrt((p1*(1-p1) + p2*(1-p2))))**2/MDE**2
    return math.ceil(n)

