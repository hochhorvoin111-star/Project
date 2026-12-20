""" Practice 6: Machine Learning Model System """

from abc import ABC, abstractmethod


class MLModel(ABC):

    @abstractmethod
    def train(self, X, y):
        pass

    @abstractmethod
    def predict(self, X):
        pass


# Create three child classes
class LinearRegression(MLModel):

    def train(self, X, y):
        self.mean_y = sum(y) / len(y)
        print("Linear Regression training completed!")

    def predict(self, X):
        return [self.mean_y for _ in X]


class DecisionTree(MLModel):

    def train(self, X, y):
        self.prediction = max(set(y), key=y.count)
        print("Decision Tree training completed!")

    def predict(self, X):
        return [self.prediction for _ in X]


class NeuralNetwork(MLModel):

    def train(self, X, y):
        self.mean_y = sum(y) / len(y)
        print("Neural Network training completed!")

    def predict(self, X):
        return [self.mean_y for _ in X]


# Create run_model() function
def run_model(model):
    X = [1, 2, 3, 4]
    y = [10, 20, 30, 40]

    model.train(X, y)

    predictions = model.predict([5, 6])

    print("Model:", model.__class__.__name__)
    print("Predictions:", predictions)
    print("-" * 40)


# Create model objects
models = [
    LinearRegression(),
    DecisionTree(),
    NeuralNetwork()
]


# Use polymorphism
for model in models:
    run_model(model)