
from digital_twin import DigitalTwin
from agent import SmartGridAgent
from demand_forecaster import DemandForecaster


def main():
    print("=" * 50)
    print("SINGLE-AGENT SMART GRID DIGITAL TWIN")
    print("=" * 50)

    # Step 1: Create Digital Twin
    digital_twin = DigitalTwin()

    # Step 2: Train demand forecasting model
    forecaster = DemandForecaster()
    forecaster.train()

    # Step 3: Predict electricity demand
    predicted_demand = forecaster.predict()

    print(f"\nPredicted Demand: {predicted_demand} MW")

    # Step 4: Create AI Agent
    agent = SmartGridAgent(digital_twin)

    # Step 5: Agent observes, decides and acts
    result = agent.act(predicted_demand)

    # Step 6: Agent receives feedback
    agent.learn(result)

    print("\nSimulation completed successfully.")


if __name__ == "__main__":
    main()
