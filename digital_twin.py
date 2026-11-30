class DigitalTwin:
    """
    A simple virtual model of a smart electricity grid.
    It tests whether the agent's power-generation decision
    can satisfy the electricity demand.
    """

    def __init__(self):
        self.energy_sources = {
            "Wind": {"capacity": 3000, "cost": 20},
            "Solar": {"capacity": 2500, "cost": 15},
            "Hydro": {"capacity": 4000, "cost": 30},
            "Geothermal": {"capacity": 2000, "cost": 40},
        }

    def simulate(self, demand, allocation):
        """Simulate the proposed power allocation."""

        total_generation = sum(allocation.values())

        unmet_demand = max(0, demand - total_generation)
        surplus = max(0, total_generation - demand)

        total_cost = sum(
            allocation[source] * self.energy_sources[source]["cost"]
            for source in allocation
        )

        is_safe = (
            unmet_demand == 0
            and all(
                allocation[source]
                <= self.energy_sources[source]["capacity"]
                for source in allocation
            )
        )

        return {
            "demand": demand,
            "total_generation": total_generation,
            "unmet_demand": unmet_demand,
            "surplus": surplus,
            "total_cost": total_cost,
            "is_safe": is_safe,
        }