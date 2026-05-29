import numpy as np
import argparse

def calculate_S_max_and_delta(eta_base, eta_var, outcome_type="double_angle", N=1000000):
    # Absolute physical constraint: Probabilities cannot exceed 1.0
    if eta_base + eta_var > 1.0:
        raise ValueError(f"Unphysical configuration: Peak efficiency ({eta_base + eta_var}) exceeds 1.0")

    a = 0.0
    a_prime = np.pi / 4
    b = np.pi / 8
    b_prime = 3 * np.pi / 8
    
    settings = [(a, b), (a, b_prime), (a_prime, b), (a_prime, b_prime)]
    lambdas = np.random.uniform(0, np.pi, N)
    
    E_results = []
    delta_results = []
    
    for angle_a, angle_b in settings:
        # Localized efficiency functions dynamically clipped to physical boundaries [0.0, 1.0]
        eta_A = np.clip(eta_base + eta_var * np.cos(angle_a - lambdas) ** 2, 0.0, 1.0)
        eta_B = np.clip(eta_base + eta_var * np.cos(angle_b - lambdas) ** 2, 0.0, 1.0)
        
        P_coincidence = eta_A * eta_B
        P_acc = np.mean(P_coincidence)
        
        # Calculate Total-Variation distance (delta) from uniform prior
        delta = 0.5 * np.mean(np.abs((P_coincidence / P_acc) - 1.0))
        delta_results.append(delta)
        
        # Outcome Function Logic
        if outcome_type == "double_angle":
            A = np.sign(np.cos(2 * (angle_a - lambdas)))
            B = np.sign(np.cos(2 * (angle_b - lambdas)))
        elif outcome_type == "single_angle":
            A = np.sign(np.cos(angle_a - lambdas))
            B = np.sign(np.cos(angle_b - lambdas))
            
        # Resolve exact zero boundary cases to strictly Boolean outputs
        A[A == 0] = 1
        B[B == 0] = 1
        
        E = np.sum(A * B * P_coincidence) / (P_acc * N)  # Wait, np.sum(A * B * P_coincidence) / P_acc / N is equivalent to np.mean(A * B * P_coincidence) / P_acc
        E_results.append(E)
        
    S = E_results[0] - E_results[1] + E_results[2] + E_results[3]
    delta_sup = max(delta_results)
    
    return S, delta_sup

def main():
    parser = argparse.ArgumentParser(description="Numerical Integration of S_max and TV Bounds in Photonic Bell Tests")
    parser.add_argument("--eta-base", type=float, default=0.48, help="Base isotropic absorption efficiency")
    parser.add_argument("--eta-var", type=float, default=0.52, help="Setting-dependent efficiency variance")
    parser.add_argument("--outcome", type=str, choices=["double_angle", "single_angle"], default="single_angle", help="Outcome model type")
    parser.add_argument("--runs", type=int, default=1000000, help="Number of simulated emissions")
    
    args = parser.parse_args()
    
    print("======================================================================")
    # 1. Literature Benchmark
    print("Running Scenario 1: Literature Benchmark (eta_var=0.05, double_angle)")
    S_A, d_A = calculate_S_max_and_delta(eta_base=0.715, eta_var=0.05, outcome_type="double_angle", N=args.runs)
    print(f"  Result: S_max = {S_A:.4f}, delta = {d_A:.4f}\n")
    
    # 2. Maximized Variance Ceiling (Double-Angle)
    print("Running Scenario 2: Maximized Variance Ceiling (eta_var=0.48, double_angle)")
    S_B, d_B = calculate_S_max_and_delta(eta_base=0.500, eta_var=0.48, outcome_type="double_angle", N=args.runs)
    print(f"  Result: S_max = {S_B:.4f}, delta = {d_B:.4f}\n")
    
    # 3. Physically Constrained Single-Angle Limit
    print("Running Scenario 3: Physically Constrained Single-Angle Limit (eta_var=0.52, single_angle)")
    S_Alt, d_Alt = calculate_S_max_and_delta(eta_base=0.480, eta_var=0.52, outcome_type="single_angle", N=args.runs)
    print(f"  Result: S_max = {S_Alt:.4f}, delta = {d_Alt:.4f}")
    print("======================================================================\n")
    
    # Run user requested configuration if provided specifically
    if args.eta_base != 0.48 or args.eta_var != 0.52 or args.outcome != "single_angle" or args.runs != 1000000:
        print(f"Running Custom Configuration: eta_base={args.eta_base}, eta_var={args.eta_var}, outcome={args.outcome}, runs={args.runs}")
        try:
            S, delta = calculate_S_max_and_delta(eta_base=args.eta_base, eta_var=args.eta_var, outcome_type=args.outcome, N=args.runs)
            print(f"  Custom Result: S_max = {S:.4f}, delta = {delta:.4f}")
        except Exception as e:
            print(f"  Error: {e}")

if __name__ == "__main__":
    main()
