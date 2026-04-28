import random
import math

class NeuralNetworkClass:

    def __init__(self):
        self.neurons = []
        self.weights = []
        self.biases = []
        self.expected = []
        self.locked = False  #prevents structure changes

    # ========================
    # STRUCTURE DEFINITIONS
    # ========================

    def defLayer(self):
        if self.locked:
            raise Exception("Network structure is locked.")
        self.neurons.append([])
        self.weights.append([])
        self.biases.append([])

    def defNeuron(self, layer):
        if self.locked:
            raise Exception("Network structure is locked.")
        self.neurons[layer].append(0.0)

    # ========================
    # INITIALIZATION
    # ========================

    def initialize(self):
        if len(self.neurons) < 2:
            raise Exception("Network must have at least 2 layers.")

        # Validate layers
        for layer in range(len(self.neurons)):
            if len(self.neurons[layer]) == 0:
                raise Exception("Each layer must have at least one neuron.")

        # Initialize weights
        for layer in range(len(self.neurons) - 1):
            self.weights[layer] = []
            n_in = len(self.neurons[layer])
            std = math.sqrt(2.0 / n_in)  # He initialization for ReLU layers
            for j in range(len(self.neurons[layer + 1])):
                w = []
                for i in range(len(self.neurons[layer])):
                    w.append(random.gauss(0, std))
                self.weights[layer].append(w)

        # Initialize biases
        for layer in range(len(self.neurons) - 1):
            # Small positive bias for hidden layers keeps neurons in the active region of Leaky ReLU
            bias_init = 0.1 if layer < len(self.neurons) - 2 else 0.0
            self.biases[layer] = [bias_init for _ in range(len(self.neurons[layer + 1]))]

        # Initialize expected output
        self.expected = [0.0 for _ in range(len(self.neurons[-1]))]

        self.locked = True  #lock structure

    # ========================
    # SAFE INPUT (USER)
    # ========================

    def setInput(self, index, value):
        if not self.locked:
            raise Exception("Network not initialized.")
        self.neurons[0][index] = value

    def setExpected(self, index, value):
        self.expected[index] = value

    # ========================
    # INTERNAL SETTERS
    # ========================

    def _setNeuron(self, layer, index, value):
        self.neurons[layer][index] = value

    def _setBias(self, layer, index, value):
        self.biases[layer][index] = value

    # ========================
    # OPERATIONS
    # ========================

    def weightedSum(self, layer, j):
        wSum = 0
        for i in range(len(self.neurons[layer])):
            wSum += self.neurons[layer][i] * self.weights[layer][j][i]
        return wSum + self.biases[layer][j]

    # Equation:
    # z_j = Σ (a_i * w_ji) + b_j

    def forwardPropagation(self):
        if not self.locked:
            raise Exception("Network not initialized.")

        last_layer = len(self.neurons) - 1

        for layer in range(len(self.neurons) - 1):
            for j in range(len(self.neurons[layer + 1])):

                z = self.weightedSum(layer, j)

                # Hidden layers → Leaky ReLU
                if layer + 1 != last_layer:
                    a = self.leaky_relu(z)
                else:
                    # Output layer → Sigmoid
                    a = self.sigmoid(z)

                self._setNeuron(layer + 1, j, a)

    # Equation:
    # a = ReLU(z)  OR  a = σ(z)

    def backPropagation(self, learning_rate=0.01):
        if not self.locked:
            raise Exception("Network not initialized.")

        zs = []
        activations = [self.neurons[0][:]]

        # ===== FORWARD PASS =====
        # Use activations buffer directly — NOT self.weightedSum(), which reads
        # self.neurons and would use stale values from a prior forwardPropagation.
        for layer in range(len(self.neurons) - 1):
            z_layer = []
            a_layer = []
            prev_a = activations[layer]

            for j in range(len(self.neurons[layer + 1])):
                z = sum(prev_a[i] * self.weights[layer][j][i]
                        for i in range(len(prev_a))) + self.biases[layer][j]

                if layer + 1 != len(self.neurons) - 1:
                    a = self.leaky_relu(z)
                else:
                    a = self.sigmoid(z)

                z_layer.append(z)
                a_layer.append(a)

            zs.append(z_layer)
            activations.append(a_layer)

        # ===== BACKWARD PASS =====
        deltas = [None] * len(self.neurons)

        last = len(self.neurons) - 1
        deltas[last] = []

        # Output layer (Sigmoid)
        for i in range(len(self.neurons[last])):
            error = activations[last][i] - self.expected[i]
            delta = error * self.sigmoid_derivative(zs[last - 1][i])
            deltas[last].append(delta)

        # Equation:
        # δ = (a - y) * σ'(z)

        # Hidden layers (Leaky ReLU)
        for layer in range(len(self.neurons) - 2, 0, -1):
            deltas[layer] = []

            for i in range(len(self.neurons[layer])):
                error = 0
                for j in range(len(self.neurons[layer + 1])):
                    error += self.weights[layer][j][i] * deltas[layer + 1][j]

                delta = error * self.leaky_relu_derivative(zs[layer - 1][i])
                deltas[layer].append(delta)

        # Equation:
        # δ_l = (W^T * δ_{l+1}) ⊙ f'(z_l)

        # ===== UPDATE =====
        for layer in range(len(self.weights)):
            for j in range(len(self.weights[layer])):
                for i in range(len(self.weights[layer][j])):
                    new_w = self.weights[layer][j][i] - learning_rate * (
                        deltas[layer + 1][j] * activations[layer][i]
                    )
                    self.weights[layer][j][i] = new_w

                new_b = self.biases[layer][j] - learning_rate * deltas[layer + 1][j]
                self._setBias(layer, j, new_b)

        # Equation:
        # w = w - α * δ * a
        # b = b - α * δ

        # Write final activations back to self.neurons so costFunction() is accurate
        for j in range(len(self.neurons[-1])):
            self.neurons[-1][j] = activations[-1][j]

    # ========================
    # COST FUNCTION
    # ========================

    def costFunction(self):
        output = self.neurons[-1]
        cSum = 0

        for i in range(len(output)):
            error = output[i] - self.expected[i]
            cSum += error * error

        return cSum / len(output)

    # Equation:
    # MSE = (1/n) Σ (y_pred - y)^2

    # ========================
    # ACTIVATION FUNCTIONS
    # ========================

    def relu(self, x):
        return max(0, x)

    def relu_derivative(self, x):
        return 1 if x > 0 else 0

    def leaky_relu(self, x, alpha=0.01):
        return x if x > 0 else alpha * x

    def leaky_relu_derivative(self, x, alpha=0.01):
        return 1 if x > 0 else alpha

    def sigmoid(self, x):
        x = max(-500.0, min(500.0, x))  # clamp to prevent math overflow
        return 1 / (1 + math.exp(-x))

    def sigmoid_derivative(self, x):
        s = self.sigmoid(x)
        return s * (1 - s)