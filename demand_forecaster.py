
import numpy as np
from sklearn.ensemble import RandomForestRegressor


class DemandForecaster:

    def __init__(self):
        self.model = RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )

    def train(self):
        # Generate 14 days of sample hourly demand data
        rng = np.random.default_rng(42)

        hours = np.tile(np.arange(24), 14)
        days = np.repeat(np.arange(14), 24)

        demand = (
            8000
            + 1200 * np.sin(2 * np.pi * (hours - 8) / 24)
            + 300 * np.sin(2 * np.pi * days / 7)
            + rng.normal(0, 100, len(hours))
        )

        X = np.column_stack((hours, days))

        self.model.fit(X, demand)

        print("Demand forecasting model trained successfully.")

    def predict(self, hour=12, day=14):
        prediction = self.model.predict(
            np.array([[hour, day]])
        )[0]

        return max(0, round(float(prediction), 2))


if __name__ == "__main__":
    forecaster = DemandForecaster()
    forecaster.train()

    predicted_demand = forecaster.predict()

    print("Predicted electricity demand:", predicted_demand, "MW")
