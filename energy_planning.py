import argparse
from typing import Dict, Any, Union, List
import numpy as np
import pandas as pd
import cvxpy as cvx
import matplotlib.pyplot as plt

def load_data(path: str) -> pd.DataFrame:
    """
    Load time series data from CSV file.
    
    Args:
        path: File path to the CSV file containing time series data
        
    Returns:
        DataFrame containing the loaded data
    """
    return pd.read_csv(path)

def build_and_solve_model(args: Dict[str, Any]) -> Dict[str, Union[float, None]]:
    """
    Build and solve the energy planning problem described in the handout.
    args is a dictionary of input constants, we extract the data into variables for you already.
    Returns a dictionary of results.

    Your should build a model, solve the model, and then populate the results dictionary with the results.
    """
    # Solar capacity factors (CFs) (how sunny it is every hour)
    solar_cf = args["solar_cf"]
    # Wind CFs (how windy it is every hour)
    wind_cf = args["wind_cf"]
    # How much money a solar panel that produces 1 kW of energy every hour at full CF costs
    solar_cost = args["solar_cost"]
    # How much money a windmill that produces 1 kW of energy every hour at full CF costs
    wind_cost = args["wind_cost"]
    # How much money a battery that stores 1 kWh of energy costs
    battery_cost = args["li_ion_cost"]
    # How much money a metal-air battery that stores 1 kWh of energy costs
    metal_air_cost = args["metal_air_cost"]
    # How efficient a battery is (How much energy you put in storage for 1 unit of energy generated)
    battery_efficiency = args["battery_efficiency"]
    # How efficient a battery is (How much energy you put in storage for 1 unit of energy generated)
    metal_air_efficiency = args["metal_air_efficiency"]
    # Total demand for every hour (kW)
    demand = args["demand"]

    # TODO: Implement model, solve model
    

    # TODO: Fill in results dictionary
    results = {}
    # How much solar was built
    results["solar_capacity"] = None
    # How much wind was built
    results["wind_capacity"] = None
    # How much the total system cost (objective value of problem)
    results["total_cost"] = None
    # how much total Li-ion battery capacity was built
    results["battery_capacity"] = None
    # How much metal-air battery capacity was built
    results["metal_air_capacity"] = None

    return results

def plan_for_RI(fraction_of_year: float) -> None:
    """
    Use data from RI to plan energy production and storage.
    Loads the desired data, processes it, and then calls build_and_solve_model.
    """

    SOLAR_COST = 0.014772123 * 1000
    WIND_COST = 0.015913707 * 1000
    BATTERY_COST = 0.007351353 * 1000
    METAL_AIR_COST = 0.000214378 * 1000
    wind_data = load_data("RI_wind.csv")
    solar_data = load_data("RI_solar.csv")
    demand_data = load_data("RI_demand.csv")
    
    # Use wind data length as reference for fraction calculation
    reference_length = len(wind_data)
    target_length = int(reference_length * fraction_of_year)
    
    wind_cf = wind_data[:target_length]
    solar_cf = solar_data[:target_length]
    demand = demand_data[:target_length]
    results = build_and_solve_model({
        "solar_cf": solar_cf["s_cfs"],
        "wind_cf": wind_cf["w_cfs"],
        "solar_cost": SOLAR_COST,
        "wind_cost": WIND_COST,
        "li_ion_cost": BATTERY_COST,
        "metal_air_cost": METAL_AIR_COST,
        "demand": demand["demand (kW)"],
        "battery_efficiency": 0.86,
        "metal_air_efficiency": 0.46
    })

    print(results)

def main(fraction_of_year: float) -> None:
    plan_for_RI(fraction_of_year)

if __name__ == "__main__":
    # Take as argument fraction of year to model
    args = argparse.ArgumentParser()
    args.add_argument("--fraction_of_year", type=float, default=1.0)
    args = args.parse_args()

    main(args.fraction_of_year)