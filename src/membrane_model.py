"""
src/membrane_model.py

Real scientific model translated from Driver.m / r2fi.m.
Converts R123 fluorescence intensity to mitochondrial membrane potential
(Delta Psi, mV) using the Huang et al. (Ann Biomed Eng. 2007;35(7):1276-1285)
intensity model, solved per-sample via constrained nonlinear optimization.

Constants and equations are preserved exactly from the original MATLAB
source; do not alter without re-verifying against MATLAB output.
"""
import numpy as np

def calculate_intensity(concentration: float) -> float:
    """
    Predict R123 fluorescence intensity for a given dye concentration.

    Direct translation of calculateI0.m (Eq. 3, Huang et al. 2007,
    heart-tissue-fit parameters).

    Parameters
    ----------
    concentration : float
        R123 dye concentration (same units/scale as used in r123_fun -
        i.e. NOT necessarily molar; matches whatever scale `re`/`rx`/`r0`
        are computed in, per the original MATLAB code).

    Returns
    -------
    float
        Predicted fluorescence intensity (baseline / no-mitochondria
        intensity model), dimensionless per the original paper's fit.
    """
    k0 = 8.15e4   # heart-tissue fit parameter (Huang et al. 2007)
    k1 = 5.16e4   # heart-tissue fit parameter (Huang et al. 2007)
    k2 = 1.01e6   # heart-tissue fit parameter (Huang et al. 2007)
    k3 = 3.91e12  # heart-tissue fit parameter (Huang et al. 2007)

    C = concentration
    return k0 * C / (1 + k1 * C + k2 * C**2 + k3 * C**3)
def _objective_function(x, observed_intensity, alfa, T, R, R123o, F, Ve, Wx, z, beta):
    """
    Objective function minimized by the optimizer for a single data point.

    Direct translation of r123_fun.m. Given a trial (re_scaled, membrane_potential)
    pair, computes how well that pair reproduces the observed intensity
    (Eq. 8, Huang et al. 2007) plus a mass-balance self-consistency term,
    combined into a single scalar to minimize.

    Parameters
    ----------
    x : array-like of shape (2,)
        x[0] : scaled dye concentration outside the mitochondria (re = 1e-8 * x[0])
        x[1] : trial membrane potential, Dfi (mV)
    observed_intensity : float
        The measured/normalized R123 intensity at this time point.
    alfa, T, R, R123o, F, Ve, Wx, z, beta : float
        Model constants (see Driver.m for definitions and units).

    Returns
    -------
    float
        Sum of squared residuals (obj1^2 + obj2^2), to be minimized.
    """
    k0 = 8.15e4  # matches k0 used inside r123_fun.m in the original MATLAB
    r0 = R123o

    re = 1e-8 * x[0]
    Dfi = x[1]
    rx = re * np.exp(z * F * Dfi / (R * T))

    Ie = calculate_intensity(re)
    Ix = calculate_intensity(rx)
    I0 = calculate_intensity(r0)

    obj1 = observed_intensity - (Ve * Ie + Wx * Ix + beta * k0 * alfa * (re + rx) / 2) / (Ve * I0)
    obj2 = 1e8 * (Ve * r0 / (Ve + alfa / 2 + (Wx + alfa / 2) * np.exp(z * F * Dfi / (R * T))) - re)

    return obj1**2 + obj2**2
def convert_intensity_to_membrane_potential(
    intensity_values,
    alfa: float = 4.49,
    T: float = 310.15,
    R: float = 8.314e-3,
    R123o: float = 1e-6,
    F: float = 0.096484,
    Ve: float = 1000,
    Wx: float = 1,
    z: float = 1,
    beta: float = 0.33,
    initial_guess=(3.824, 160),
    bounds=((1e-3, 1e2), (0, 250)),
):
    """
    Convert a sequence of R123 intensity measurements into mitochondrial
    membrane potential (Delta Psi, mV), one independent optimization per
    sample.

    Direct translation of r2fi.m: for each intensity value, solves a
    constrained nonlinear least-squares problem (MATLAB's fmincon, here
    scipy.optimize.minimize) for (re_scaled, Dfi), keeping only the
    converged Dfi (membrane potential).

    Parameters
    ----------
    intensity_values : array-like
        Sequence of observed/normalized R123 intensity values.
    alfa, T, R, R123o, F, Ve, Wx, z, beta : float
        Model constants - defaults match Driver.m exactly.
    initial_guess : tuple of (float, float)
        Starting point for each optimization, matches Driver.m's x0.
    bounds : tuple of (tuple, tuple)
        Bounds for (x[0], x[1]) = (scaled re, Dfi), matches Driver.m's
        lb=[1e-3, 0], ub=[1e2, 250].

    Returns
    -------
    list of float
        Membrane potential (mV) for each input intensity value, in the
        same order as the input.

    Raises
    ------
    RuntimeError
        If the optimizer fails to converge for any data point. Raised
        rather than silently returning a bad value, so problems are
        visible rather than hidden.
    """
    from scipy.optimize import minimize

    membrane_potentials = []

    for i, observed_intensity in enumerate(intensity_values):
        result = minimize(
            _objective_function,
            x0=initial_guess,
            args=(observed_intensity, alfa, T, R, R123o, F, Ve, Wx, z, beta),
            method="L-BFGS-B",
            bounds=bounds,
        )

        if not result.success:
            raise RuntimeError(
                f"Optimization failed to converge at data point index {i} "
                f"(observed intensity={observed_intensity}). "
                f"Solver message: {result.message}"
            )

        Dfi = result.x[1]
        membrane_potentials.append(Dfi)

    return membrane_potentials