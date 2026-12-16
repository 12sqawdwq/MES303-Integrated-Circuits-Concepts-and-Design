%% MES303TC Laboratory 2 Reference Script (Study Reference Only)
% Covers Q1-Q4 from Laboratory_2.pdf using the exact stated numerical models.
clear; clc; close all;

%% Q1: CMOS Delay and Transistor Sizing
W = linspace(1, 20, 200);   % Dimensionless width scale factor
R_unit = 10e3;              % 10 kOhm for unit-width reference device
C_external = 10e-15;        % 10 fF external load
C_unit = 0.5e-15;           % 0.5 fF per unit of width scale

R = R_unit ./ W;
tpd_fixed = R .* C_external;                % Fixed load (s)
CL_total  = C_external + C_unit .* W;       % Including parasitic cap (F)
tpd_total = R .* CL_total;                  % Total delay (s)

[tpd2_min, idx_min] = min(tpd_total);
fprintf('Q1(b): Min tpd2 in [1,20] is %.2f ps at W = %.2f (asymptotic limit = %.2f ps)\n', ...
    tpd2_min * 1e12, W(idx_min), R_unit * C_unit * 1e12);

figure('Name', 'Lab 2 Q1: Delay vs Width Scale');
plot(W, tpd_fixed * 1e12, '--', 'LineWidth', 1.6, 'DisplayName', 'Fixed load C_{external}');
hold on; grid on;
plot(W, tpd_total * 1e12, '-', 'LineWidth', 1.8, 'DisplayName', 'With C_{parasitic} = C_{unit}W');
hold off;
xlabel('Dimensionless Width Scale W');
ylabel('Propagation Delay t_{pd} (ps)');
title('Q1: CMOS Delay vs. Transistor Width Scale');
legend('Location', 'northeast');

%% Q2: Logical Effort and Multistage Logic
% (a) Single-stage inverter delay
h = linspace(1, 16, 100);
g = 1; p = 1;
d = g * h + p;

figure('Name', 'Lab 2 Q2(a): Single-Stage Delay');
plot(h, d, 'LineWidth', 1.8); grid on;
xlabel('Electrical Effort h = C_{out}/C_{in}');
ylabel('Normalized Delay d (units of \tau)');
title('Q2(a): Inverter Normalized Delay d = gh + p');

% (b) Optimal number of stages for F = 64, P = N
N = 1:8;
F = 64;
P = N;
D = N .* (F .^ (1 ./ N)) + P;
[Dmin, idx] = min(D);
Nbest = N(idx);
stage_effort = F ^ (1 / Nbest);
fprintf('Q2(b): Best N = %d, D_min = %.2f tau, stage effort = %.2f\n', ...
    Nbest, Dmin, stage_effort);

figure('Name', 'Lab 2 Q2(b): Multistage Path Delay');
plot(N, D, '-o', 'LineWidth', 1.8); grid on;
xlabel('Number of Stages N');
ylabel('Normalized Path Delay D (units of \tau)');
title('Q2(b): Path Delay D(N) = N F^{1/N} + N (F = 64)');

%% Q3: CMOS Dynamic Switching Power
CL = 150e-15;       % 150 fF
VDD = 1.0;          % 1.0 V
f_sweep = linspace(0.1e9, 5e9, 200);
alpha_list = [1.0, 0.5, 0.1];

% (a) Power at 1 GHz and frequency sweep
fprintf('Q3(a) at f = 1 GHz, VDD = 1.0 V:\n');
for a = alpha_list
    P_1G = a * CL * VDD^2 * 1e9;
    fprintf('  alpha = %.1f -> P_switching = %.2f uW\n', a, P_1G * 1e6);
end

figure('Name', 'Lab 2 Q3(a): Power vs Frequency');
hold on; grid on;
for a = alpha_list
    P_sw = a * CL * VDD^2 .* f_sweep;
    plot(f_sweep / 1e9, P_sw * 1e6, 'LineWidth', 1.6, ...
        'DisplayName', sprintf('\\alpha = %.1f', a));
end
hold off;
xlabel('Clock Frequency f (GHz)');
ylabel('Switching Power P_{switching} (\muW)');
title('Q3(a): Dynamic Switching Power vs. Frequency');
legend('Location', 'northwest');

% (b) Supply-voltage sweep (alpha = 0.1, f = 1 GHz)
VDD_sweep = linspace(0.5, 1.2, 200);
P_VDD = 0.1 * CL .* (VDD_sweep .^ 2) * 1e9;

figure('Name', 'Lab 2 Q3(b): Power vs VDD');
plot(VDD_sweep, P_VDD * 1e6, 'LineWidth', 1.8); grid on;
xlabel('Supply Voltage V_{DD} (V)');
ylabel('Switching Power P_{switching} (\muW)');
title('Q3(b): Switching Power vs. V_{DD} (\alpha = 0.1, f = 1 GHz)');

%% Q4: Interconnect Resistance, Capacitance, and Elmore Delay
L = linspace(0.1, 10, 200); % Wire length in mm
R_driver = 1e3;             % 1 kOhm
R_wire = 100 .* L;          % 100 Ohm/mm * L (Ohms)
C_wire = 0.2e-12 .* L;      % 0.2 pF/mm * L (Farads)

t_driver = R_driver .* C_wire;
t_wire   = (R_driver + R_wire ./ 2) .* C_wire;

figure('Name', 'Lab 2 Q4(a): Interconnect Delay');
plot(L, t_driver * 1e9, '--', 'LineWidth', 1.6, 'DisplayName', 'Driver-only: R_{driver} C_{wire}');
hold on; grid on;
plot(L, t_wire * 1e9, '-', 'LineWidth', 1.8, 'DisplayName', 'Elmore: (R_{driver} + R_{wire}/2) C_{wire}');
hold off;
xlabel('Wire Length L (mm)');
ylabel('Delay Estimate (ns)');
title('Q4(a): Interconnect Delay vs. Wire Length');
legend('Location', 'northwest');

figure('Name', 'Lab 2 Q4(a): R_wire and C_wire');
subplot(2, 1, 1);
plot(L, R_wire, 'LineWidth', 1.6); grid on;
xlabel('Wire Length L (mm)'); ylabel('R_{wire} (\Omega)');
title('Wire Resistance vs. Length');

subplot(2, 1, 2);
plot(L, C_wire * 1e12, 'LineWidth', 1.6); grid on;
xlabel('Wire Length L (mm)'); ylabel('C_{wire} (pF)');
title('Wire Capacitance vs. Length');
