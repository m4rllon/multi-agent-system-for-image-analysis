import mesa
from agents.controller_agent import GeminiAgent

class MoneyModel(mesa.Model):
    """A model with some number of agents."""

    def __init__(self, n=1, seed=None):
        super().__init__(seed=seed)
        self.num_agents = n

        # Create agents
        user_prompt = "Encontre imagems com pessoas usando roupas da cor azul"

        GeminiAgent.create_agents(model=self, n=n, user_prompt=user_prompt)
        
    def step(self):
        print('='*40)
        self.agents.shuffle_do("step")
        print('='*40)
        return