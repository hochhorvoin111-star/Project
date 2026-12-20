""" Practice 6: AI and Data Science Model System """
class MLModel:
    def __init__(self, model_name, learning_rate):
        self.model_name = model_name
        self.learning_rate = learning_rate

    def train(self):
        print(f"Training {self.model_name} ...")

    def predict(self, data):
        return "No prediction available"


class LinearRegression(MLModel):
    def __init__(self, learning_rate):
        super().__init__("Linear Regression", learning_rate)

    def train(self):                          # override
        print(f"Training {self.model_name} ...")

    def predict(self, data):                  # override
        return 125.5


class DecisionTree(MLModel):
    def __init__(self, learning_rate):
        super().__init__("Decision Tree", learning_rate)

    def train(self):                          # override
        print(f"Training {self.model_name} ...")

    def predict(self, data):                  # override
        return "Class A"


class NeuralNetwork(MLModel):
    def __init__(self, learning_rate, epochs):
        super().__init__("Neural Network", learning_rate)
        self.epochs = epochs

    def train(self):                          # override
        print(f"Epochs : {self.epochs}")
        print(f"Training {self.model_name} ...")

    def predict(self, data):                  # override
        return 0.95


# Create objects of all three models
lr = LinearRegression(0.01)
dt = DecisionTree(0.1)
nn = NeuralNetwork(0.001, 100)

print("========== MACHINE LEARNING MODELS ==========")
print()

for model in [lr, dt, nn]:
    print(f"Model : {model.model_name}")
    model.train()
    print(f"Prediction : {model.predict([1, 2, 3])}")
    print()