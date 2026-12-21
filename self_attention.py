import numpy as np


# 1. मान लो हमारे वाक्य में 3 शब्द हैं (जैसे: ["राजा", "ने", "आदेश"])
# और हर शब्द का Embedding वेक्टर 4 नंबरों का है (d_model = 4)

np.random.seed(42)
X = np.array([
    [1.0, 0.5, 0.2, 0.8],  # शब्द 1: "राजा"
    [0.1, 0.2, 0.9, 0.1],  # शब्द 2: "ने"
    [0.9, 0.6, 0.3, 0.7]   # शब्द 3: "आदेश" ("राजा" से मिलता-जुलता वेक्टर)
])

# 2. Q, K, V बनाने के लिए Weight Matrices (ट्रेनिंग में मॉडल इन्हें सीखता है)
d_k = 4
W_Q = np.random.randn(4, d_k)
W_K = np.random.randn(4, d_k)
W_V = np.random.randn(4, d_k)

# 3. हर शब्द के लिए Q (Query), K (Key), और V (Value) निकालना
Q = X @ W_Q  # (3, 4)
K = X @ W_K  # (3, 4)
V = X @ W_V  # (3, 4)

# 4. Scaled Dot-Product Attention का असली फॉर्मूला:
# Step A: Q और K का डॉट प्रोडक्ट + sqrt(d_k) से भाग
scores = (Q @ K.T) / np.sqrt(d_k)

# Step B: Softmax फंक्शन (ताकि हर पंक्ति का जोड़ 1 यानी 100% हो जाए)
def softmax(x):
    exp_x = np.exp(x - np.max(x, axis=-1, keepdims=True))
    return exp_x / np.sum(exp_x, axis=-1, keepdims=True)

attention_weights = softmax(scores)


# Step C: Attention Weights को Value (V) से गुणा करना
output = attention_weights @ V


# ==========================================
# रिजल्ट प्रिंट करके देखें:
# ==========================================
print("1. Attention Weights (हर शब्द का दूसरे पर कितना फोकस है - % में):")
print(np.round(attention_weights * 100, 1))

print("\n2. Final Output (नए Contextual Embeddings):")
print(np.round(output, 3))
