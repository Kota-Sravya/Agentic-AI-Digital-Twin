class SmartGridAgent:
    """
    A single agent that observes electricity demand
    and decides how much power each energy source should generate.
    """

    def __init__(self, digital_twin):
        self.digital_twin = digital_twin

    def observe(self, demand):
        """Observe the current electricity demand."""
        print(f"\nAgent observed electricity demand: {demand} MW")

    def decide(self, demand):
        """
        Decide how to allocate power generation.
        Lower-cost energy sources are used first.
        """

        remaining_demand = demand
        allocation = {}

        # Sort energy sources by generation cost
        sources = sorted(
            self.digital_twin.energy_sources.items(),
            key=lambda item: item[1]["cost"]
        )

        for source, details in sources:
            capacity = details["capacity"]

            generation = min(remaining_demand, capacity)

            allocation[source] = generation
            remaining_demand -= generation

        return allocation

    def act(self, demand):
        """Make a decision and test it using the Digital Twin."""

        self.observe(demand)

        allocation = self.decide(demand)

        print("\nAgent's Power Allocation:")

        for source, power in allocation.items():
            print(f"{source}: {power} MW")

        # Test the decision in the Digital Twin
        result = self.digital_twin.simulate(demand, allocation)

        return result

    def learn(self, result):
        """Learn from feedback provided by the Digital Twin."""

        if result["is_safe"]:
            print("\nFeedback: Decision is SAFE and demand is satisfied.")
        else:
            print("\nFeedback: Decision needs improvement.")

        print(f"Total generation: {result['total_generation']} MW")
        print(f"Unmet demand: {result['unmet_demand']} MW")
        print(f"Total generation cost: {result['total_cost']}")