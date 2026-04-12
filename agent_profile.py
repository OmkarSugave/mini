import copy
import random
import numpy as np


class AgentProfile:
    def __init__(self, name, priorities):
        self.name = name
        self.priorities = priorities
        self.state = None

        # 🔥 DQN PARAMETERS
        self.alpha = 0.01
        self.gamma = 0.9
        self.epsilon = 0.05

        self.actions = ["study", "build_project", "network", "rest"]

        # 🔥 Neural Network Weights (simple linear model)
        self.weights = np.random.rand(4, len(self.actions))
        self.bias = np.zeros(len(self.actions))

        self.last_state_vec = None
        self.last_action_idx = None

    def attach_state(self, user_state):
        self.state = copy.deepcopy(user_state)

    # -----------------------------------
    # 🔥 STATE VECTOR (NUMERIC INPUT)
    # -----------------------------------
    def get_state_vector(self):

        s = self.state

        return np.array([
            s.energy / 10,
            s.stress / 10,
            s.ai_knowledge / 10,
            s.risk_taking / 10
        ])

    # -----------------------------------
    # 🔥 FORWARD PASS (Q VALUES)
    # -----------------------------------
    def predict_q(self, state_vec):
        return np.dot(state_vec, self.weights) + self.bias

    # -----------------------------------
    # 🔥 ACTION SELECTION
    # -----------------------------------
    def decide_action(self):

        state_vec = self.get_state_vector()

        if random.random() < self.epsilon:
            action_idx = random.randint(0, len(self.actions) - 1)
        else:
            q_values = self.predict_q(state_vec)
            action_idx = int(np.argmax(q_values))

        action = self.actions[action_idx]

        # 🔥 BEHAVIORAL OVERRIDE (IMPORTANT)
        if self.state.energy < 3 or self.state.stress > 8:
            action = "rest"
            action_idx = self.actions.index("rest")

        self.last_state_vec = state_vec
        self.last_action_idx = action_idx

        return action

    # -----------------------------------
    # 🔥 TRAIN (DQN UPDATE)
    # -----------------------------------
    def update_q(self, reward):

        if self.last_state_vec is None:
            return

        current_q = self.predict_q(self.last_state_vec)

        target = current_q.copy()

        # Bellman update
        target[self.last_action_idx] = reward + self.gamma * np.max(current_q)

        # Gradient update
        error = target - current_q

        self.weights += self.alpha * np.outer(self.last_state_vec, error)
        self.bias += self.alpha * error

    # -----------------------------------
    # 🔥 DISPLAY MODEL INFO
    # -----------------------------------
    def get_model_info(self):
        return {
            "weights": self.weights.tolist(),
            "bias": self.bias.tolist()
        }

    def summary(self):
        return {
            "name": self.name,
            "priorities": self.priorities,
            "state": self.state.summary()
        }