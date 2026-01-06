import numpy as np


class SGD:
    def __init__(self, learning_rate=0.01, l1=0.0, l2=0.0):
        self.lr = learning_rate
        self.l1 = l1
        self.l2 = l2

    def update(self, layer_idx, weights, biases, dw, db):
        if self.l1 > 0:
            dw += self.l1 * np.sign(weights)
            db += self.l1 * np.sign(biases)
        if self.l2 > 0:
            dw += self.l2 * weights
            db += self.l2 * biases

        new_w = weights - self.lr * dw
        new_b = biases - self.lr * db
        return new_w, new_b


class Adam:
    def __init__(self, learning_rate=0.001, beta1=0.9, beta2=0.999, epsilon=1e-8, l1=0.0, l2=0.0):
        self.lr = learning_rate
        self.beta1 = beta1
        self.beta2 = beta2
        self.epsilon = epsilon
        self.l1 = l1
        self.l2 = l2
        self.t = 0

        self.m_w, self.v_w = {}, {}
        self.m_b, self.v_b = {}, {}

    def update(self, layer_idx, weights, biases, dw, db):
        self.t += 1

        if layer_idx not in self.m_w:
            self.m_w[layer_idx] = np.zeros_like(weights)
            self.v_w[layer_idx] = np.zeros_like(weights)
            self.m_b[layer_idx] = np.zeros_like(biases)
            self.v_b[layer_idx] = np.zeros_like(biases)

        if self.l1 > 0:
            dw += self.l1 * np.sign(weights)
            db += self.l1 * np.sign(biases)
        if self.l2 > 0:
            dw += self.l2 * weights
            db += self.l2 * biases

        self.m_w[layer_idx] = self.beta1 * self.m_w[layer_idx] + (1 - self.beta1) * dw
        self.m_b[layer_idx] = self.beta1 * self.m_b[layer_idx] + (1 - self.beta1) * db
        self.v_w[layer_idx] = self.beta2 * self.v_w[layer_idx] + (1 - self.beta2) * (dw ** 2)
        self.v_b[layer_idx] = self.beta2 * self.v_b[layer_idx] + (1 - self.beta2) * (db ** 2)

        m_w_hat = self.m_w[layer_idx] / (1 - self.beta1 ** self.t)
        m_b_hat = self.m_b[layer_idx] / (1 - self.beta1 ** self.t)
        v_w_hat = self.v_w[layer_idx] / (1 - self.beta2 ** self.t)
        v_b_hat = self.v_b[layer_idx] / (1 - self.beta2 ** self.t)

        new_w = weights - self.lr * m_w_hat / (np.sqrt(v_w_hat) + self.epsilon)
        new_b = biases - self.lr * m_b_hat / (np.sqrt(v_b_hat) + self.epsilon)

        return new_w, new_b