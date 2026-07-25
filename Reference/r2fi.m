function Dfi = r2fi(data)
% R2FI  Convert measured Rhodamine-123 (R123) intensity to mitochondrial
%       membrane potential.
%
%   Dfi = r2fi(data) takes a vector of observed intensities "data" and,
%   for each sample, solves a constrained nonlinear optimization
%   (fmincon) for the dye concentration outside the mitochondria and the
%   membrane potential that best reproduce that intensity, using the
%   Huang et al. (Ann Biomed Eng. 2007;35(7):1276-1285) intensity model.
%
%   This file merges what used to be three separate files
%   (r2fi.m, r123_fun.m, calculateI0.m) into a single function file:
%   r123_fun and calculateI0 are now local (sub)functions defined below,
%   only callable from within this file.

    for j = 1:1:length(data)
        I = data(j);
        x0 = [3.824, 160];  % initial value

        A = [];   b = [];
        Aeq = []; beq = [];
        lb = [1e-3 0];   ub = [1e2 250];

        x = fmincon(@(x) r123_fun(x, I), x0, A, b, Aeq, beq, lb, ub);
        fi(j) = x(2);
    end
    Dfi = fi;
end

%% ------------------------------------------------------------------
function obj_fmincon = r123_fun(x, I)
% R123_FUN  Objective function for the r2fi fit (formerly r123_fun.m).

    %% Global variables
    global alfa T R R123o F Ve Wx z beta
    F = 0.096484;    % Faraday constant kJ mol^{-1} mV^{-1}, [coulomb/mole]
    T = 310.15;      % Temperature K
    k0 = 8.15e4;
    r0 = R123o;

    %%
    re = 1e-8*x(1);        % Dye conc. outside mitochondria
    Dfi = x(2);             % Membrane potential
    rx = re*exp(z*F*Dfi/(R*T));  % Nernst eq. -> Dye conc. in the matrix

    Ie = calculateI0(re);   % Dye intensity outside mitochondria
    Ix = calculateI0(rx);   % Dye intensity, mitochondrial matrix
    I0 = calculateI0(r0);   % Initial dye intensity

    obj1 = I - (Ve*Ie + Wx*Ix + beta*k0*alfa*(re+rx)/2)/(Ve*I0);  % eq 8, Huang paper
    obj2 = 1e8*(Ve*r0/(Ve + alfa/2 + (Wx+alfa/2)*exp(z*F*Dfi/(R*T))) - re);

    obj_fmincon = abs(obj1^2) + abs(obj2^2);
end

%% ------------------------------------------------------------------
function I0 = calculateI0(C)
% CALCULATEI0  R123 intensity model (formerly calculateI0.m).
%
%   I0 = calculateI0(C) returns the predicted dye intensity for a given
%   R123 concentration C, per Eq. 3 in Huang, Ann Biomed Eng. 2007
%   July;35(7):1276-1285 (parameters fit for Heart tissue).

    % k = 1.1;      % Xiao parameter for lung
    k  = 1;          % can be altered for better fitting
    k0 = k*8.15e4;   % parameter obtained from fitting in the Huang paper for Heart
    k1 = 5.16e4;     % parameter obtained from fitting in the Huang paper for Heart
    k2 = 1.01e6;     % parameter obtained from fitting in the Huang paper for Heart
    k3 = 3.91e12;    % parameter obtained from fitting in the Huang paper for Heart

    % I: observed intensity : C: R123 concentration
    I0 = k0*C/(1 + k1*C + k2*C^2 + k3*C.^3);  % intensity at time 0, no mito present (baseline)
end
