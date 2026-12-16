%% MES303TC Laboratory 1 Reference Script (Study Reference Only)
% Covers Q1-Q5 from Laboratory_1.pdf using illustrative 1.0 V CMOS parameters.
% Replace device parameters with those specified by your instructor before use.
clear; clc; close all;

%% Illustrative Parameters (Replace with instructor-specified values)
VDD = 1.0;          % Supply voltage (V)
VTN = 0.30;         % nMOS threshold voltage (V)
VTP = -0.30;        % pMOS threshold voltage (V)
k_n = 200e-6;       % mu_n * Cox (A/V^2)
k_p = 80e-6;        % mu_p * Cox (A/V^2)
Wn = 4; Ln = 2;     % Dimensionless ratio W/L for nMOS (Q5: 4/2)
Wp = 8; Lp = 2;     % Dimensionless ratio W/L for pMOS (Q5: 8/2)
beta_n = k_n * (Wn / Ln);
beta_p = k_p * (Wp / Lp);

% Non-ideal parameters (illustrative)
lambda = 0.15;      % Channel-length modulation (1/V)
theta  = 0.25;      % Mobility degradation factor (1/V)
Vdsat_max = 0.45;   % Velocity saturation effective Vdsat cap (V)

%% Q1: Ideal Long-Channel nMOS ID-VDS Characteristics
VDS = linspace(0, VDD, 500);
VGS_list = [0.4, 0.6, 0.8, 1.0];

figure('Name', 'Lab 1 Q1: Ideal nMOS ID-VDS');
hold on; grid on;
for VGS = VGS_list
    ID = zeros(size(VDS));
    for i = 1:length(VDS)
        if VGS <= VTN
            ID(i) = 0;
        elseif VDS(i) < (VGS - VTN)
            ID(i) = beta_n * ((VGS - VTN) * VDS(i) - 0.5 * VDS(i)^2);
        else
            ID(i) = 0.5 * beta_n * (VGS - VTN)^2;
        end
    end
    plot(VDS, ID * 1e6, 'LineWidth', 1.5, ...
        'DisplayName', sprintf('V_{GS} = %.1f V', VGS));
end
hold off;
xlabel('V_{DS} (V)'); ylabel('I_D (\muA)');
title('Q1: Ideal Long-Channel nMOS Output Characteristics');
legend('Location', 'northwest');

%% Q2: Ideal vs Non-Ideal nMOS Characteristics
figure('Name', 'Lab 1 Q2: Ideal vs Non-Ideal nMOS');
hold on; grid on;
for VGS = [0.6, 1.0]
    ID_ideal = zeros(size(VDS));
    ID_nonideal = zeros(size(VDS));
    Vov = max(VGS - VTN, 0);
    % Effective mobility degradation factor
    mu_factor = 1 / (1 + theta * Vov);
    % Velocity-limited saturation voltage
    Vdsat_eff = (Vov * Vdsat_max) / (Vov + Vdsat_max + eps);
    for i = 1:length(VDS)
        % Ideal
        if VGS <= VTN
            ID_ideal(i) = 0;
        elseif VDS(i) < Vov
            ID_ideal(i) = beta_n * (Vov * VDS(i) - 0.5 * VDS(i)^2);
        else
            ID_ideal(i) = 0.5 * beta_n * Vov^2;
        end
        % Non-ideal (CLM + mobility degradation + velocity saturation)
        if VGS <= VTN
            ID_nonideal(i) = 0;
        elseif VDS(i) < Vdsat_eff
            ID_nonideal(i) = beta_n * mu_factor * ...
                (Vov * VDS(i) - 0.5 * VDS(i)^2) * (1 + lambda * VDS(i));
        else
            ID_nonideal(i) = beta_n * mu_factor * ...
                (Vov * Vdsat_eff - 0.5 * Vdsat_eff^2) * (1 + lambda * VDS(i));
        end
    end
    plot(VDS, ID_ideal * 1e6, '--', 'LineWidth', 1.4, ...
        'DisplayName', sprintf('Ideal V_{GS}=%.1fV', VGS));
    plot(VDS, ID_nonideal * 1e6, '-', 'LineWidth', 1.6, ...
        'DisplayName', sprintf('Non-ideal V_{GS}=%.1fV', VGS));
end
hold off;
xlabel('V_{DS} (V)'); ylabel('I_D (\muA)');
title('Q2: Ideal vs Non-Ideal nMOS Characteristics');
legend('Location', 'northwest');

%% Q3: pMOS |ID|-VSD Characteristics
VSD = linspace(0, VDD, 500);
VSG_list = [0.4, 0.6, 0.8, 1.0];

figure('Name', 'Lab 1 Q3: pMOS |ID|-VSD');
hold on; grid on;
for VSG = VSG_list
    IDp = zeros(size(VSD));
    for i = 1:length(VSD)
        if VSG <= abs(VTP)
            IDp(i) = 0;
        elseif VSD(i) < (VSG - abs(VTP))
            IDp(i) = beta_p * ((VSG - abs(VTP)) * VSD(i) - 0.5 * VSD(i)^2);
        else
            IDp(i) = 0.5 * beta_p * (VSG - abs(VTP))^2;
        end
    end
    plot(VSD, abs(IDp) * 1e6, 'LineWidth', 1.5, ...
        'DisplayName', sprintf('V_{SG} = %.1f V', VSG));
end
hold off;
xlabel('V_{SD} (V)'); ylabel('|I_D| (\muA)');
title('Q3: Ideal pMOS Output Characteristics');
legend('Location', 'northwest');

%% Q4: Switching-Speed Parameter Investigation (tf ~ CL * 0.6*VDD / IDn)
CL_nom = 50e-15;    % 50 fF nominal load
Cin    = 5e-15;     % 5 fF per fan-out gate
IDn_sat_nom = 0.5 * k_n * (Wn / Ln) * (VDD - VTN)^2;

figure('Name', 'Lab 1 Q4: Fall Time Parameter Sweeps');
subplot(2, 2, 1);
Wn_vec = linspace(1, 16, 100);
tf_Wn = (CL_nom * 0.6 * VDD) ./ (0.5 * k_n * (Wn_vec / Ln) * (VDD - VTN)^2);
plot(Wn_vec, tf_Wn * 1e12, 'LineWidth', 1.5); grid on;
xlabel('W_n (um or unit)'); ylabel('t_f (ps)'); title('Effect of W_n');

subplot(2, 2, 2);
Ln_vec = linspace(0.5, 4, 100);
tf_Ln = (CL_nom * 0.6 * VDD) ./ (0.5 * k_n * (Wn ./ Ln_vec) * (VDD - VTN)^2);
plot(Ln_vec, tf_Ln * 1e12, 'LineWidth', 1.5); grid on;
xlabel('L_n (um or unit)'); ylabel('t_f (ps)'); title('Effect of L_n');

subplot(2, 2, 3);
CL_vec = linspace(10e-15, 200e-15, 100);
tf_CL = (CL_vec * 0.6 * VDD) / IDn_sat_nom;
plot(CL_vec * 1e15, tf_CL * 1e12, 'LineWidth', 1.5); grid on;
xlabel('C_L (fF)'); ylabel('t_f (ps)'); title('Effect of C_L');

subplot(2, 2, 4);
n_vec = 1:10;
CL_fan = 10e-15 + n_vec * Cin;
tf_fan = (CL_fan * 0.6 * VDD) / IDn_sat_nom;
plot(n_vec, tf_fan * 1e12, '-o', 'LineWidth', 1.5); grid on;
xlabel('Fan-out n'); ylabel('t_f (ps)'); title('Effect of Fan-out n');

%% Q5: Equation-Based CMOS Inverter Transient Simulation (ode45)
CL_inv = 50e-15;    % Load capacitance (F)
t_step = 25e-12;    % Input LOW -> HIGH step at 25 ps
tspan = [0, 300e-12];
Vout0 = VDD;

ode_fun = @(t, Vout) inverter_ode(t, Vout, t_step, VDD, VTN, VTP, beta_n, beta_p, CL_inv);
opts = odeset('RelTol', 1e-8, 'AbsTol', 1e-10);
[t, Vout] = ode45(ode_fun, tspan, Vout0, opts);

Vin = double(t >= t_step) * VDD;

% Measure t_pdf and t_f (80% to 20%)
t_80 = interp1(Vout, t, 0.8 * VDD);
t_50 = interp1(Vout, t, 0.5 * VDD);
t_20 = interp1(Vout, t, 0.2 * VDD);
t_pdf = t_50 - t_step;
t_f   = t_20 - t_80;
fprintf('Q5 Results: t_pdf = %.2f ps, t_f (80%%-20%%) = %.2f ps\n', ...
    t_pdf * 1e12, t_f * 1e12);

figure('Name', 'Lab 1 Q5: CMOS Inverter Transient');
plot(t * 1e12, Vin, '--', 'LineWidth', 1.4, 'DisplayName', 'V_{in}(t)');
hold on; grid on;
plot(t * 1e12, Vout, '-', 'LineWidth', 1.8, 'DisplayName', 'V_{out}(t)');
yline(0.8 * VDD, ':k', '0.8 V_{DD}', 'HandleVisibility', 'off');
yline(0.5 * VDD, ':k', '0.5 V_{DD}', 'HandleVisibility', 'off');
yline(0.2 * VDD, ':k', '0.2 V_{DD}', 'HandleVisibility', 'off');
hold off;
xlabel('Time (ps)'); ylabel('Voltage (V)');
title('Q5: CMOS Inverter Step Response (Equation-Based ODE)');
legend('Location', 'northeast');

function dVdt = inverter_ode(t, Vout, t_step, VDD, VTN, VTP, beta_n, beta_p, CL)
    if t < t_step
        Vin = 0;
    else
        Vin = VDD;
    end
    VGS = Vin;
    VDS = Vout;
    VSG = VDD - Vin;
    VSD = VDD - Vout;

    % nMOS current
    if VGS <= VTN
        Idn = 0;
    elseif VDS < (VGS - VTN)
        Idn = beta_n * ((VGS - VTN) * VDS - 0.5 * VDS^2);
    else
        Idn = 0.5 * beta_n * (VGS - VTN)^2;
    end

    % pMOS current (magnitude)
    if VSG <= abs(VTP)
        Idp = 0;
    elseif VSD < (VSG - abs(VTP))
        Idp = beta_p * ((VSG - abs(VTP)) * VSD - 0.5 * VSD^2);
    else
        Idp = 0.5 * beta_p * (VSG - abs(VTP))^2;
    end

    dVdt = (Idp - Idn) / CL;
end
