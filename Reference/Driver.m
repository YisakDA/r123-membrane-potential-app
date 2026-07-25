%% Clear workspace
clear all; close all; clc;

%% Decleration of Global Variables
global alfa T R R123o F Ve Wx z beta
F = 0.096484;    % Faraday constant kJ mol^{-1} mV^{-1}, Faraday 's constant [coulomb/mole]
T = 310.15;      % Tempreture K                                 
R = 8.314e-3;    % Gas constant [kJ/K/mol]
R123o = 1e-6;    % Initial dye concentration (For our work is 1uM, for the paper it is 200e-9)
beta = 0.33;     % from the paper
alfa = 4.49;     % from the paper
Ve = 1000;       % Buffer volum
% Ve = 4*273;    % Buffer volum base on the paper
Wx = 1;
z = 1;

%% Read the data
% Assumes the Excel file has exactly 2 columns: column 1 = Time,
% column 2 = Intensity.
disp('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~');
Data = xlsread('Data_10_08_2019',1);
start = 5;      steps = 1;

Time = Data(5:497,1);
L = length(Time);
Intensity = Data(5:497,2);
%Mean_Intensity = mean(Intensity(5:121));
%Normalized_Intensity = Intensity/Mean_Intensity;          % Normalized to W/O the mito
Delta_Psi = r2fi(Intensity(start:steps:end))    % Convert intensity to membrane potential

figure(1);
subplot(2,1,1);
plot(Time(start:steps:end)/60,Intensity(start:steps:end),'m');
% legend('F_Cx_PM');
xlabel('Time (min)')
ylabel('Normailized R123 intensity')
subplot(2,1,2);
plot(Time(start:steps:end)/60,Delta_Psi,'m');
xlabel('Time (min)')
ylabel('Membrane potential (mV)')
ylim([100 200]);