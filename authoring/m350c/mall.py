# MATH350 Mathematics for Artificial Intelligence.

M('m350-m01', {'m350.embeddings': 'vectors, embeddings and similarity', 'm350.layers': 'matrices as layers', 'm350.softmax': 'softmax and numerical stability'})

L('Embeddings and similarity', 18, ['m350.embeddings'], [
    ('Meaning as vectors', '''
        Models represent words, images and users as vectors (**embeddings**) so that similar things are close.

        **Cosine similarity** cos θ = a·b/(|a||b|) compares direction, ignoring length: 1 same direction, 0 unrelated, −1 opposite.

        Search engines and recommendation systems retrieve the nearest embeddings to a query.
    ''', 'Nearest neighbours by cosine similarity', '''
        import math
        emb = {"motor": [0.9, 0.1, 0.3], "engine": [0.85, 0.15, 0.35], "banana": [0.05, 0.9, 0.1], "gear": [0.7, 0.05, 0.6]}
        cos = lambda a, b: sum(x * y for x, y in zip(a, b)) / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))
        q = emb["motor"]
        print(sorted(((round(cos(q, v), 4), k) for k, v in emb.items() if k != "motor"), reverse=True))
    '''),
    ('Distances and normalisation', '''
        Euclidean distance depends on length; cosine doesn't. Normalising vectors to unit length makes the dot product equal the cosine and turns nearest-neighbour search into maximum dot product.

        In high dimensions random vectors are almost orthogonal: cosine near 0 is the "unrelated" baseline.
    ''', 'Random high-dimensional vectors are nearly orthogonal', '''
        import random, math
        random.seed(1)
        for d in (3, 100, 1000):
            a = [random.gauss(0, 1) for _ in range(d)]
            b = [random.gauss(0, 1) for _ in range(d)]
            c = sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))
            print(d, round(c, 3))
    ''')],
    [P('Cosine similarity of (1, 0) and (0, 1)', 0, 'Perpendicular.'),
     P('Cosine similarity of (1, 2) and (2, 4)', 1, 'Same direction.'),
     P('Cosine (four decimals) of (3, 4) and (4, 3)', 24/25, '24/25.', tol=0.0001),
     P('Length of (0.6, 0.8)', 1, 'Unit vector.')],
    [('Cosine similarity ignores...', ['vector length', 'direction'], 0, ''),
     ('For unit vectors, the dot product equals...', ['the cosine similarity', 'the distance'], 0, '')],
    ('Tiny semantic search', [
        ('Bag-of-words vectors for short documents', 'import math\ndocs = ["torque wrench for bolts", "engine oil change", "bolt torque specs", "banana bread recipe"]\nvocab = sorted({w for d in docs for w in d.split()})\nvec = lambda text: [text.split().count(w) for w in vocab]'),
        ('Rank documents for the query "torque bolts"', 'cos = lambda a, b: sum(x * y for x, y in zip(a, b)) / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)) or 1)\nq = vec("torque bolts")\nprint(sorted(((round(cos(q, vec(d)), 3), d) for d in docs), reverse=True)[:2])')]),
    ('Normalise', '''
        Print (3, 4, 12) normalised to unit length as a list of fractions rounded to 4 decimals.
    ''', 'import math\nv = [3, 4, 12]\nn = math.sqrt(sum(x * x for x in v))\nprint([round(x / n, 4) for x in v])', 'Length 13.'),
    ('Cosine similarity?', 'a·b/(|a||b|): how aligned two vectors are, regardless of length.'))

L('Matrices as layers', 18, ['m350.layers'], [
    ('A layer is a matrix multiply', '''
        A dense layer computes y = σ(Wx + b): matrix W (weights), bias b, nonlinearity σ.

        - Shapes: W is (outputs × inputs)
        - Batches: stack inputs as rows; Y = σ(XWᵀ + b)
        - Parameters: outputs × inputs + outputs

        Without the nonlinearity, stacked layers collapse into one matrix: depth needs σ (ReLU max(0, z), tanh, sigmoid).
    ''', 'A two-layer forward pass', '''
        W1 = [[0.5, -0.2], [0.3, 0.8], [-0.6, 0.1]]  ## 3 hidden × 2 inputs
        b1 = [0.1, 0.0, -0.1]
        W2 = [[1.0, -1.0, 0.5]]  ## 1 output × 3 hidden
        relu = lambda v: [max(0.0, z) for z in v]
        x = [1.0, 2.0]
        h = relu([sum(w * xi for w, xi in zip(row, x)) + b for row, b in zip(W1, b1)])
        y = sum(w * hi for w, hi in zip(W2[0], h))
        print([round(v, 3) for v in h], round(y, 3))
    '''),
    ('Linear layers collapse', '''
        W₂(W₁x) = (W₂W₁)x: two linear layers are one linear layer. Nonlinearities are what let networks approximate curved decision boundaries.
    ''', 'Counting parameters', '''
        layers = [784, 128, 64, 10]
        params = sum(a * b + b for a, b in zip(layers, layers[1:]))
        print(params)
    ''')],
    [P('Parameters in a 784 → 128 dense layer', 100480, '784·128 + 128.'),
     P('ReLU(−3.2)', 0, 'max(0, z).'),
     P('Output of W = [[2, 1]], b = [1] on x = (3, 4)', 11, '6 + 4 + 1.'),
     P('Shape rows of W for 10 inputs → 5 outputs', 5, 'Outputs × inputs.')],
    [('Without nonlinearities, a deep network is...', ['equivalent to one linear layer', 'more powerful'], 0, ''),
     ('W for 10 inputs and 5 outputs has shape...', ['5 × 10', '10 × 5'], 0, '')],
    ('Batch forward pass', [
        ('A batch of 4 inputs through one layer', 'X = [[1, 0], [0, 1], [1, 1], [2, -1]]\nW = [[0.5, -1.0], [1.5, 0.5]]\nb = [0.0, -0.5]'),
        ('ReLU outputs for the whole batch', 'Y = [[max(0.0, sum(w * x for w, x in zip(row, xi)) + bb) for row, bb in zip(W, b)] for xi in X]\nprint(Y)')]),
    ('Parameter count', '''
        Print the parameter count of a network with layer sizes 100 → 50 → 50 → 1.
    ''', 'layers = [100, 50, 50, 1]\nprint(sum(a * b + b for a, b in zip(layers, layers[1:])))', 'Weights plus biases for each layer.'),
    ('Why do networks need nonlinear activations?', 'Stacked linear layers collapse into a single linear map.'))

L('Softmax and numerical stability', 18, ['m350.softmax'], [
    ('Scores to probabilities', '''
        softmax(z)ᵢ = e^{zᵢ}/Σⱼe^{zⱼ}: positive, sums to 1, preserves order.

        Naively, e^{1000} overflows. **Subtract the max first**: softmax(z) = softmax(z − max z), mathematically identical and numerically safe.

        **Temperature**: softmax(z/T). Low T → sharper (near argmax); high T → flatter (more random sampling in text generation).
    ''', 'Naive vs stable softmax', '''
        import math
        def naive(z):
            e = [math.exp(v) for v in z]
            return [v / sum(e) for v in e]
        def stable(z):
            m = max(z)
            e = [math.exp(v - m) for v in z]
            return [v / sum(e) for v in e]
        z = [1000.0, 1001.0, 1002.0]
        try:
            print(naive(z))
        except OverflowError as err:
            print("overflow:", err)
        print([round(p, 4) for p in stable(z)])
    '''),
    ('Log-sum-exp', '''
        log Σ e^{zᵢ} = m + log Σ e^{zᵢ − m}. Used everywhere probabilities get multiplied: computing in log space avoids underflow when multiplying thousands of small probabilities.
    ''', 'Temperature', '''
        import math
        z = [2.0, 1.0, 0.1]
        for T in (0.5, 1.0, 5.0):
            m = max(v / T for v in z)
            e = [math.exp(v / T - m) for v in z]
            print(T, [round(x / sum(e), 3) for x in e])
    ''')],
    [P('softmax of (0, 0): first entry', 0.5, 'Equal scores.'),
     P('softmax (four decimals) of (2, 0): first entry', 'math.exp(2)/(math.exp(2)+1)', 'e²/(e² + 1).', tol=0.0001),
     P('log-sum-exp (four decimals) of (1000, 1000)', '1000+math.log(2)', 'm + log 2.', tol=0.0001)],
    [('Why subtract the max in softmax?', ['To avoid overflow; the result is unchanged', 'To change the probabilities'], 0, ''),
     ('Lower temperature makes the distribution...', ['sharper', 'flatter'], 0, '')],
    ('Log-space probabilities', [
        ('Multiplying 2000 small probabilities underflows', 'import math\nps = [0.01] * 2000\nprod = 1.0\nfor p in ps:\n    prod *= p'),
        ('The log-probability is fine', 'print(prod, round(sum(math.log(p) for p in ps), 3))')]),
    ('Stable softmax', '''
        Print the stable softmax of [3, 1, 0.2] rounded to 4 decimals.
    ''', 'import math\nz = [3, 1, 0.2]\nm = max(z)\ne = [math.exp(v - m) for v in z]\nprint([round(v / sum(e), 4) for v in e])', 'Subtract the max first.'),
    ('Stable softmax trick?', 'Subtract the maximum score before exponentiating; the probabilities are unchanged.'))

M('m350-m02', {'m350.loss': 'loss functions', 'm350.gd': 'gradient descent and learning rates', 'm350.sgd': 'stochastic gradient descent and momentum'})

L('Loss functions', 18, ['m350.loss'], [
    ('Measuring wrongness', '''
        Training minimises a **loss**:

        - **Mean squared error** (regression): mean of (y − ŷ)². Punishes big errors heavily.
        - **Mean absolute error**: mean |y − ŷ|. Robust to outliers.
        - **Cross-entropy** (classification): −log p(correct class). Confidently wrong answers cost a lot.

        The loss defines what "good" means. Choose it to match what matters in the application.
    ''', 'MSE vs MAE with an outlier', '''
        y = [3.0, 4.0, 5.0, 6.0]
        pred = [2.8, 4.1, 5.2, 16.0]  ## one terrible prediction
        mse = sum((a - b) ** 2 for a, b in zip(y, pred)) / 4
        mae = sum(abs(a - b) for a, b in zip(y, pred)) / 4
        print(round(mse, 4), round(mae, 4))
    '''),
    ('Cross-entropy intuition', '''
        Predict the true class with probability 0.9: loss 0.105. With 0.5: 0.693. With 0.01: 4.6. The loss grows without bound as confidence in the wrong answer rises.
    ''', 'Cross-entropy of predictions', '''
        import math
        for p in (0.99, 0.9, 0.5, 0.1, 0.01):
            print(p, round(-math.log(p), 4))
    ''')],
    [P('MSE of errors 1, −1, 2, 0', 1.5, '(1 + 1 + 4 + 0)/4.'),
     P('MAE of errors 1, −1, 2, 0', 1, '4/4.'),
     P('Cross-entropy (four decimals) when the true class gets p = 0.5', 'math.log(2)', '−log 0.5.', tol=0.0001)],
    [('Which loss is more robust to outliers?', ['MAE', 'MSE'], 0, ''),
     ('Cross-entropy punishes most...', ['confident wrong predictions', 'uncertain predictions'], 0, '')],
    ('Loss surface', [
        ('MSE of y = wx for data from y = 2x, over a grid of w', 'xs = [1, 2, 3, 4]\nys = [2.1, 3.9, 6.2, 7.8]\nloss = lambda w: sum((y - w * x) ** 2 for x, y in zip(xs, ys)) / len(xs)'),
        ('Best w on the grid', 'print(min((round(loss(w / 100), 4), w / 100) for w in range(100, 300)))')]),
    ('Binary cross-entropy', '''
        Labels [1, 0, 1], predicted probabilities [0.8, 0.3, 0.6]. Print the mean binary cross-entropy rounded to 4 decimals.
    ''', 'import math\ny, p = [1, 0, 1], [0.8, 0.3, 0.6]\nprint(round(-sum(t * math.log(q) + (1 - t) * math.log(1 - q) for t, q in zip(y, p)) / 3, 4))', '−[y log p + (1 − y) log(1 − p)].'),
    ('MSE vs cross-entropy?', 'MSE for regression; cross-entropy for classification, harshly penalising confident mistakes.'))

L('Gradient descent', 20, ['m350.gd'], [
    ('Walking downhill', '''
        θ ← θ − η∇L(θ). The learning rate η is the step size.

        - Too small: painfully slow
        - Too large: overshoots, oscillates or diverges
        - On a quadratic bowl with curvature λ, stable only if η < 2/λ_max

        Plot (or print) the loss every few steps: a loss that increases means η is too big.
    ''', 'Learning rates on a quadratic', '''
        def run(eta, steps=50):
            w = 5.0
            for _ in range(steps):
                w -= eta * 2 * (w - 1)  ## L = (w − 1)², curvature 2
            return w
        for eta in (0.01, 0.1, 0.9, 1.1):
            print(eta, round(run(eta), 4))
    '''),
    ('Fitting a model by descent', '''
        Linear regression by gradient descent: ∂L/∂w = (2/n)Σ(ŷ − y)x, ∂L/∂b = (2/n)Σ(ŷ − y). It reaches the same answer as the normal equations, and the same loop trains models with millions of parameters.
    ''', 'Regression by gradient descent', '''
        xs = [1, 2, 3, 4, 5]
        ys = [3.1, 4.9, 7.2, 8.8, 11.1]
        w, b, eta = 0.0, 0.0, 0.02
        for _ in range(5000):
            gw = sum(2 * (w * x + b - y) * x for x, y in zip(xs, ys)) / 5
            gb = sum(2 * (w * x + b - y) for x, y in zip(xs, ys)) / 5
            w, b = w - eta * gw, b - eta * gb
        print(round(w, 4), round(b, 4))
    ''')],
    [P('One step from w = 5 on L = (w − 1)² with η = 0.1', 4.2, 'w − η·2(w − 1).'),
     P('Max stable η for curvature 2', 1, '2/λ.'),
     P('Gradient of (w − 1)² at w = 3', 4, '2(w − 1).')],
    [('A loss that grows during training suggests...', ['the learning rate is too large', 'the model is finished'], 0, ''),
     ('Gradient descent steps...', ['against the gradient', 'along the gradient'], 0, '')],
    ('Learning-rate finder', [
        ('Final loss after 100 steps for a range of η on L = 3w²', 'def final(eta):\n    w = 1.0\n    for _ in range(100):\n        w -= eta * 6 * w\n        if abs(w) > 1e6:\n            return float("inf")\n    return 3 * w * w'),
        ('Which rates converge?', 'for eta in (0.01, 0.1, 0.3, 0.33, 0.34):\n    print(eta, final(eta))')]),
    ('Descent steps', '''
        Minimise L(w) = (w − 4)² + 1 from w = 0 with η = 0.25 for 6 steps. Print w rounded to 6 decimals.
    ''', 'w = 0.0\nfor _ in range(6):\n    w -= 0.25 * 2 * (w - 4)\nprint(round(w, 6))', 'Each step halves the distance to 4.'),
    ('Gradient descent update?', 'θ ← θ − η∇L(θ), with learning rate η small enough to be stable.'))

L('SGD and momentum', 18, ['m350.sgd'], [
    ('Mini-batches', '''
        Full-data gradients are expensive. **Stochastic gradient descent** estimates the gradient from a small random batch: noisy but cheap, and the noise can help escape poor regions.

        An **epoch** is one pass through the data.

        **Momentum** v ← βv − η∇L; θ ← θ + v smooths the noise and speeds progress along consistent directions. **Adam** adds per-parameter step scaling; it's the common default.
    ''', 'SGD on a regression', '''
        import random
        random.seed(2)
        data = [(x, 3 * x + 2 + random.gauss(0, 1)) for x in [random.uniform(0, 5) for _ in range(500)]]
        w, b, eta = 0.0, 0.0, 0.01
        for epoch in range(20):
            random.shuffle(data)
            for i in range(0, 500, 20):
                batch = data[i:i + 20]
                gw = sum(2 * (w * x + b - y) * x for x, y in batch) / len(batch)
                gb = sum(2 * (w * x + b - y) for x, y in batch) / len(batch)
                w, b = w - eta * gw, b - eta * gb
        print(round(w, 2), round(b, 2))
    '''),
    ('Adam in a few lines', '''
        m ← β₁m + (1 − β₁)g, v ← β₂v + (1 − β₂)g², with bias correction, then θ ← θ − η m̂/(√v̂ + ε). Typical β₁ = 0.9, β₂ = 0.999.
    ''', 'Adam on an ill-conditioned bowl', '''
        import math
        x, y = 5.0, 5.0
        m = [0.0, 0.0]
        v = [0.0, 0.0]
        b1, b2, eta = 0.9, 0.999, 0.1
        for t in range(1, 301):
            g = [2 * x, 200 * y]  ## L = x² + 100y²
            m = [b1 * mi + (1 - b1) * gi for mi, gi in zip(m, g)]
            v = [b2 * vi + (1 - b2) * gi * gi for vi, gi in zip(v, g)]
            mh = [mi / (1 - b1 ** t) for mi in m]
            vh = [vi / (1 - b2 ** t) for vi in v]
            x -= eta * mh[0] / (math.sqrt(vh[0]) + 1e-8)
            y -= eta * mh[1] / (math.sqrt(vh[1]) + 1e-8)
        print(round(x, 4), round(y, 4))
    ''')],
    [P('Batches per epoch: 500 samples, batch size 20', 25, '500/20.'),
     P('Momentum velocity: β = 0.9, v = 2, gradient 1, η = 0.1', 1.7, '0.9·2 − 0.1·1.'),
     P('Adam bias correction factor 1/(1 − 0.9¹) at step 1', 10, '1/0.1.')],
    [('SGD gradients are...', ['noisy estimates from mini-batches', 'exact'], 0, ''),
     ('Momentum helps by...', ['averaging gradient directions over steps', 'increasing the batch size'], 0, '')],
    ('Momentum vs plain', [
        ('Ill-conditioned bowl L = x² + 25y²', 'def run(beta, eta=0.035, steps=150):\n    x, y, vx, vy = 5.0, 1.0, 0.0, 0.0\n    for _ in range(steps):\n        vx = beta * vx - eta * 2 * x\n        vy = beta * vy - eta * 50 * y\n        x, y = x + vx, y + vy\n    return round(x * x + 25 * y * y, 8)'),
        ('Final loss without and with momentum', 'print(run(0.0), run(0.8))')]),
    ('Epoch count', '''
        A dataset of 60,000 images with batch size 128 is trained for 10 epochs. Print the number of update steps (batches rounded up per epoch).
    ''', 'import math\nprint(math.ceil(60000 / 128) * 10)', 'Steps per epoch × epochs.'),
    ('What is SGD?', 'Gradient descent using gradients estimated on small random batches.'))

M('m350-m03', {'m350.comp-graph': 'computational graphs', 'm350.backprop': 'backpropagation', 'm350.grad-check': 'matrix derivatives and gradient checking'})

L('Computational graphs', 18, ['m350.comp-graph'], [
    ('Breaking a computation into steps', '''
        Any model is a graph of simple operations: add, multiply, exp, ReLU. Each node knows its local derivative.

        f = (x + y)·z with x = 2, y = 3, z = 4: q = x + y = 5, f = qz = 20.

        Derivatives flow backward by the chain rule: ∂f/∂z = q = 5, ∂f/∂q = z = 4, ∂f/∂x = ∂f/∂q · ∂q/∂x = 4.
    ''', 'Forward and backward by hand', '''
        x, y, z = 2.0, 3.0, 4.0
        q = x + y
        f = q * z
        df_dq, df_dz = z, q
        df_dx, df_dy = df_dq * 1, df_dq * 1
        print(f, df_dx, df_dy, df_dz)
    '''),
    ('Fan-out adds gradients', '''
        If a value feeds several places, its gradient is the **sum** of the gradients from each use. f = x·x: two uses, each contributes x, total 2x.
    ''', 'A sigmoid neuron graph', '''
        import math
        w, x, b = 0.5, 2.0, -0.3
        z = w * x + b
        s = 1 / (1 + math.exp(-z))
        ds_dz = s * (1 - s)  ## sigmoid derivative
        print(round(s, 6), round(ds_dz * x, 6), round(ds_dz * w, 6), round(ds_dz, 6))  ## ds/dw, ds/dx, ds/db
    ''')],
    [P('∂f/∂x for f = (x + y)z at z = 4', 4, 'z.'),
     P('∂f/∂z for f = (x + y)z at x = 2, y = 3', 5, 'x + y.'),
     P('Derivative of sigmoid (four decimals) at z = 0', 0.25, 's(1 − s) = 0.25.', tol=0.0001),
     P('d/dx of x·x at x = 3 (two uses summed)', 6, '3 + 3.')],
    [('When a value is used twice, its gradient...', ['is the sum of both contributions', 'is the larger one'], 0, ''),
     ('Gradients in a graph flow...', ['backward from the output', 'forward from the inputs'], 0, '')],
    ('Tiny autodiff', [
        ('A scalar value that records how it was made', 'class V:\n    def __init__(self, v, parents=()):\n        self.v, self.g, self.parents = v, 0.0, parents\n    def __add__(self, o):\n        return V(self.v + o.v, ((self, 1.0), (o, 1.0)))\n    def __mul__(self, o):\n        return V(self.v * o.v, ((self, o.v), (o, self.v)))\n    def backward(self, g=1.0):\n        self.g += g\n        for p, local in self.parents:\n            p.backward(g * local)'),
        ('Gradients of f = (x + y)·z + x·x', 'x, y, z = V(2.0), V(3.0), V(4.0)\nf = (x + y) * z + x * x\nf.backward()\nprint(f.v, x.g, y.g, z.g)')]),
    ('Chain by hand', '''
        f = (a·b + c)² with a = 1, b = 2, c = 3. Print f and ∂f/∂a.
    ''', 'a, b, c = 1, 2, 3\nu = a * b + c\nprint(u * u, 2 * u * b)', '∂f/∂a = 2u·b.'),
    ('What is a computational graph?', 'A model broken into simple operations whose local derivatives combine by the chain rule.'))

L('Backpropagation', 22, ['m350.backprop'], [
    ('The chain rule, organised', '''
        For a network: forward pass computes and stores every intermediate value; backward pass applies the chain rule from the loss back to every weight, reusing stored values.

        For a dense layer z = Wx + b, with upstream gradient δ = ∂L/∂z:
        - ∂L/∂W = δ xᵀ
        - ∂L/∂b = δ
        - ∂L/∂x = Wᵀ δ (passed to the previous layer)

        Cost of the backward pass ≈ 2× the forward pass, regardless of the number of parameters.
    ''', 'One neuron learning OR', '''
        import math
        data = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 1)]
        w, b, eta = [0.0, 0.0], 0.0, 1.0
        sig = lambda z: 1 / (1 + math.exp(-z))
        for _ in range(2000):
            for (x1, x2), y in data:
                p = sig(w[0] * x1 + w[1] * x2 + b)
                d = p - y  ## dL/dz for sigmoid + cross-entropy
                w = [w[0] - eta * d * x1, w[1] - eta * d * x2]
                b -= eta * d
        print([round(sig(w[0] * a + w[1] * c + b), 3) for (a, c), _ in data])
    '''),
    ('Vanishing and exploding gradients', '''
        Backprop multiplies many local derivatives. Sigmoid derivatives ≤ 0.25, so through 20 layers gradients can shrink like 0.25²⁰. ReLU, careful initialisation, normalisation layers and residual connections keep them healthy.
    ''', 'Gradient through many sigmoid layers', '''
        print([f"{0.25 ** n:.1e}" for n in (1, 5, 10, 20)])
    ''')],
    [P('∂L/∂b of a layer when δ = 0.3', 0.3, '∂L/∂b = δ.'),
     P('∂L/∂w for δ = 0.3 and input x = 2', 0.6, 'δ·x.'),
     P('Sigmoid+cross-entropy gradient dL/dz for p = 0.8, y = 1', -0.2, 'p − y.')],
    [('∂L/∂x passed to the previous layer is...', ['Wᵀδ', 'Wδ'], 0, ''),
     ('Vanishing gradients come from...', ['multiplying many small derivatives', 'large learning rates'], 0, '')],
    ('Two-layer network learns XOR', [
        ('Setup: 2 inputs, 4 tanh hidden units, sigmoid output', 'import math, random\nrandom.seed(3)\nX = [(0, 0), (0, 1), (1, 0), (1, 1)]\nY = [0, 1, 1, 0]\nW1 = [[random.uniform(-1, 1) for _ in range(2)] for _ in range(4)]\nb1 = [0.0] * 4\nW2 = [random.uniform(-1, 1) for _ in range(4)]\nb2 = 0.0\nsig = lambda z: 1 / (1 + math.exp(-z))'),
        ('Train with backpropagation and show predictions', 'eta = 0.5\nfor _ in range(5000):\n    for x, y in zip(X, Y):\n        h = [math.tanh(sum(w * xi for w, xi in zip(W1[j], x)) + b1[j]) for j in range(4)]\n        p = sig(sum(W2[j] * h[j] for j in range(4)) + b2)\n        d2 = p - y\n        d1 = [d2 * W2[j] * (1 - h[j] ** 2) for j in range(4)]\n        W2 = [W2[j] - eta * d2 * h[j] for j in range(4)]\n        b2 -= eta * d2\n        W1 = [[W1[j][i] - eta * d1[j] * x[i] for i in range(2)] for j in range(4)]\n        b1 = [b1[j] - eta * d1[j] for j in range(4)]\nprint([round(sig(sum(W2[j] * math.tanh(sum(w * xi for w, xi in zip(W1[j], x)) + b1[j]) for j in range(4)) + b2)) for x in X])')]),
    ('Single update', '''
        A linear neuron ŷ = wx with w = 0.5, x = 2, target 3, loss (ŷ − y)². Print the gradient dL/dw and the new w after one step with η = 0.1.
    ''', 'w, x, y = 0.5, 2, 3\ng = 2 * (w * x - y) * x\nprint(g, w - 0.1 * g)', 'dL/dw = 2(ŷ − y)x.'),
    ('Backpropagation?', 'Applying the chain rule backward through the network, reusing forward-pass values, to get every weight’s gradient.'))

L('Gradient checking', 18, ['m350.grad-check'], [
    ('Trust, but verify', '''
        Hand-written gradients are easy to get wrong. Compare with a numerical estimate:

        ∂L/∂θ ≈ (L(θ + h) − L(θ − h))/(2h), h ≈ 10⁻⁵.

        Relative error |a − n|/max(|a|, |n|) below ~10⁻⁷ is good; above ~10⁻³ means a bug. Check on a few random parameters, with double precision.
    ''', 'Checking a gradient', '''
        import math
        L = lambda w: math.log(1 + math.exp(-3 * w)) + 0.1 * w * w
        dL = lambda w: -3 / (1 + math.exp(3 * w)) + 0.2 * w
        w, h = 0.7, 1e-5
        num = (L(w + h) - L(w - h)) / (2 * h)
        print(f"{abs(dL(w) - num) / max(abs(dL(w)), abs(num)):.1e}")
    '''),
    ('Useful matrix derivatives', '''
        - ∂(aᵀx)/∂x = a
        - ∂(xᵀAx)/∂x = (A + Aᵀ)x (= 2Ax for symmetric A)
        - ∂‖Ax − b‖²/∂x = 2Aᵀ(Ax − b): the least-squares gradient

        Check each numerically once and you'll trust them forever.
    ''', 'Least-squares gradient check', '''
        A = [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]]
        b = [1.0, 0.0, 2.0]
        x = [0.3, -0.2]
        f = lambda x: sum((sum(A[i][j] * x[j] for j in range(2)) - b[i]) ** 2 for i in range(3))
        r = [sum(A[i][j] * x[j] for j in range(2)) - b[i] for i in range(3)]
        grad = [2 * sum(A[i][j] * r[i] for i in range(3)) for j in range(2)]
        h = 1e-6
        num = [(f([x[k] + (h if k == j else 0) for k in range(2)]) - f([x[k] - (h if k == j else 0) for k in range(2)])) / (2 * h) for j in range(2)]
        print([round(g, 6) for g in grad], [round(n, 6) for n in num])
    ''')],
    [P('Numerical derivative of w² at 3 with h = 0.001', 6, 'Central difference, exact for quadratics.', tol=1e-6),
     P('∂(aᵀx)/∂x₁ for a = (4, −1)', 4, 'Gradient is a.'),
     P('∂(xᵀAx)/∂x₁ for A = I (2×2) at x = (3, 1)', 6, '2Ax.')],
    [('A relative error of 10⁻² in a gradient check means...', ['a likely bug', 'everything is fine'], 0, ''),
     ('Gradient checks should use...', ['double precision and central differences', 'single precision'], 0, '')],
    ('Check the XOR network', [
        ('Loss of a tiny network as a function of one weight', 'import math\nW = [0.4, -0.7]\nx, y = (1.0, 0.5), 1.0\ndef loss(w0):\n    z = w0 * x[0] + W[1] * x[1]\n    p = 1 / (1 + math.exp(-z))\n    return -math.log(p)\nanalytic = lambda w0: (1 / (1 + math.exp(-(w0 * x[0] + W[1] * x[1]))) - y) * x[0]'),
        ('Analytic vs numerical gradient', 'h = 1e-5\nnum = (loss(W[0] + h) - loss(W[0] - h)) / (2 * h)\nprint(round(analytic(W[0]), 8), round(num, 8))')]),
    ('Relative error', '''
        Analytic gradient 0.31415, numerical 0.31416. Print the relative error in `.1e` format.
    ''', 'a, n = 0.31415, 0.31416\nprint(f"{abs(a - n) / max(abs(a), abs(n)):.1e}")', '|a − n|/max.'),
    ('How do you check a gradient?', 'Compare it with a central-difference numerical estimate at a few points; relative error should be tiny.'))

M('m350-m04', {'m350.entropy': 'entropy and information', 'm350.kl': 'cross-entropy and KL divergence', 'm350.metrics': 'evaluation metrics'})

L('Entropy', 18, ['m350.entropy'], [
    ('Measuring uncertainty', '''
        **Entropy** H(p) = −Σ pᵢ log₂ pᵢ (bits): the average surprise, or the minimum average bits per symbol to encode outcomes.

        - Fair coin: 1 bit
        - Certain outcome: 0 bits
        - Uniform over n outcomes: log₂ n bits (the maximum)

        Compression works by giving frequent symbols short codes.
    ''', 'Entropy of a few distributions', '''
        import math
        H = lambda ps: -sum(p * math.log2(p) for p in ps if p > 0)
        print(H([0.5, 0.5]), round(H([0.9, 0.1]), 4), H([0.25] * 4), H([1.0]))
    '''),
    ('Entropy of text', '''
        Letter frequencies in English give ~4.1 bits per letter; using context (previous letters) cuts it to ~1–1.5 bits. That gap is exactly what language models exploit.
    ''', 'Character entropy of a sentence', '''
        import math
        from collections import Counter
        text = "the quick brown fox jumps over the lazy dog the end"
        c = Counter(text)
        n = len(text)
        print(round(-sum(v / n * math.log2(v / n) for v in c.values()), 4), round(math.log2(len(c)), 4))
    ''')],
    [P('Entropy (bits) of a fair coin', 1, '−2·½ log₂ ½.'),
     P('Entropy (bits) of a fair 8-sided die', 3, 'log₂ 8.'),
     P('Entropy (bits, four decimals) of (0.9, 0.1)', '-(0.9*math.log2(0.9)+0.1*math.log2(0.1))', 'Sum −p log p.', tol=0.0001)],
    [('Entropy is maximised by...', ['the uniform distribution', 'a certain outcome'], 0, ''),
     ('Entropy measures...', ['average uncertainty (surprise)', 'the variance'], 0, '')],
    ('Huffman code lengths', [
        ('Build a Huffman tree with a heap', 'import heapq\nfreq = {"e": 40, "t": 25, "a": 15, "o": 10, "z": 10}\nheap = [(f, i, {s: 0}) for i, (s, f) in enumerate(freq.items())]\nheapq.heapify(heap)\ncount = len(heap)\nwhile len(heap) > 1:\n    f1, _, d1 = heapq.heappop(heap)\n    f2, _, d2 = heapq.heappop(heap)\n    merged = {s: l + 1 for s, l in {**d1, **d2}.items()}\n    heapq.heappush(heap, (f1 + f2, count, merged))\n    count += 1\nlengths = heap[0][2]'),
        ('Average code length vs entropy', 'import math\ntotal = sum(freq.values())\navg = sum(freq[s] * lengths[s] for s in freq) / total\nH = -sum(f / total * math.log2(f / total) for f in freq.values())\nprint(dict(sorted(lengths.items())), round(avg, 3), round(H, 3))')]),
    ('Password entropy', '''
        A password of 12 characters chosen uniformly from 62 symbols. Print its entropy in bits, rounded to 2 decimals.
    ''', 'import math\nprint(round(12 * math.log2(62), 2))', 'n log₂ |alphabet|.'),
    ('Entropy?', 'H = −Σ p log₂ p: average surprise in bits, maximal for uniform distributions.'))

L('Cross-entropy and KL divergence', 18, ['m350.kl'], [
    ('Comparing distributions', '''
        **Cross-entropy** H(p, q) = −Σ pᵢ log qᵢ: average bits when the truth is p but you code using q.

        **KL divergence** D(p‖q) = H(p, q) − H(p) = Σ pᵢ log(pᵢ/qᵢ) ≥ 0, zero only if p = q. Not symmetric.

        Training a classifier with cross-entropy loss = minimising KL from the true labels to the model's predictions.
    ''', 'KL is not symmetric', '''
        import math
        KL = lambda p, q: sum(a * math.log(a / b) for a, b in zip(p, q) if a > 0)
        p, q = [0.8, 0.2], [0.5, 0.5]
        print(round(KL(p, q), 5), round(KL(q, p), 5))
    '''),
    ('Perplexity', '''
        Language models report **perplexity** = e^{cross-entropy} (natural log): the effective number of equally likely choices per token. Lower is better; a perplexity of 10 means the model is about as uncertain as choosing among 10 options.
    ''', 'Perplexity from token probabilities', '''
        import math
        probs = [0.4, 0.1, 0.25, 0.05, 0.3]  ## probability the model gave each actual next token
        ce = -sum(math.log(p) for p in probs) / len(probs)
        print(round(ce, 4), round(math.exp(ce), 3))
    ''')],
    [P('KL (five decimals, nats) of (0.8, 0.2) from (0.5, 0.5)', '0.8*math.log(1.6)+0.2*math.log(0.4)', 'Σ p log(p/q).', tol=0.00001),
     P('KL of a distribution from itself', 0, 'p = q.'),
     P('Perplexity of a model giving every token p = 0.1', 10, 'e^{−log 0.1}.')],
    [('KL divergence is...', ['non-negative and not symmetric', 'a true distance'], 0, ''),
     ('Lower perplexity means...', ['better predictions', 'more randomness'], 0, '')],
    ('Bigram perplexity', [
        ('Character bigram model with add-one smoothing', 'import math\nfrom collections import Counter\ntrain = "the motor turns the gear and the gear turns the wheel " * 5\ntest = "the gear turns the motor "\nalpha = sorted(set(train + test))\npairs = Counter(zip(train, train[1:]))\nfirst = Counter(train[:-1])\nprob = lambda a, b: (pairs[(a, b)] + 1) / (first[a] + len(alpha))'),
        ('Perplexity on the test text', 'ce = -sum(math.log(prob(a, b)) for a, b in zip(test, test[1:])) / (len(test) - 1)\nprint(round(math.exp(ce), 3), len(alpha))')]),
    ('Cross-entropy', '''
        True distribution p = [1, 0, 0] (one-hot), model q = [0.7, 0.2, 0.1]. Print the cross-entropy in nats rounded to 4 decimals.
    ''', 'import math\nprint(round(-math.log(0.7), 4))', 'Only the true class term survives.'),
    ('Cross-entropy loss and KL?', 'Minimising cross-entropy against fixed true labels is the same as minimising KL divergence to them.'))

L('Evaluation metrics', 18, ['m350.metrics'], [
    ('Beyond accuracy', '''
        Confusion matrix: TP, FP, TN, FN.

        - **Precision** TP/(TP + FP): of the alarms, how many were real?
        - **Recall** TP/(TP + FN): of the real cases, how many were caught?
        - **F1**: harmonic mean of the two

        On imbalanced data (1% fraud), a model that always says "no fraud" is 99% accurate and useless. Choose the threshold for the costs of each error type.
    ''', 'Accuracy can lie', '''
        TP, FP, FN, TN = 0, 0, 10, 990  ## always predicts negative
        print((TP + TN) / 1000, TP / max(TP + FN, 1))
        TP, FP, FN, TN = 8, 40, 2, 950
        prec, rec = TP / (TP + FP), TP / (TP + FN)
        print(round((TP + TN) / 1000, 3), round(prec, 3), rec, round(2 * prec * rec / (prec + rec), 3))
    '''),
    ('Thresholds and ROC', '''
        Raising the threshold trades recall for precision. The ROC curve plots true-positive rate vs false-positive rate over all thresholds; its area (AUC) is the probability a random positive scores above a random negative.
    ''', 'AUC by counting pairs', '''
        pos = [0.9, 0.8, 0.75, 0.6, 0.4]
        neg = [0.7, 0.5, 0.3, 0.2, 0.1, 0.05]
        pairs = sum(1.0 if p > n else 0.5 if p == n else 0.0 for p in pos for n in neg)
        print(round(pairs / (len(pos) * len(neg)), 4))
    ''')],
    [P('Precision: TP = 8, FP = 40', '8/48', 'TP/(TP + FP).', tol=0.0001),
     P('Recall: TP = 8, FN = 2', 0.8, 'TP/(TP + FN).'),
     P('F1 (four decimals) for precision 0.5, recall 0.8', '2*0.5*0.8/1.3', '2PR/(P + R).', tol=0.0001),
     P('AUC of a random classifier', 0.5, 'Coin flip ordering.')],
    [('On heavily imbalanced data, accuracy is...', ['misleading', 'the best metric'], 0, ''),
     ('Missing real cases is measured by...', ['recall', 'precision'], 0, '')],
    ('Threshold sweep', [
        ('Scores and labels from a classifier', 'scores = [0.95, 0.9, 0.85, 0.7, 0.65, 0.6, 0.5, 0.4, 0.3, 0.2]\nlabels = [1, 1, 0, 1, 0, 1, 0, 0, 1, 0]'),
        ('Precision and recall at three thresholds', 'for t in (0.8, 0.6, 0.35):\n    tp = sum(1 for s, l in zip(scores, labels) if s >= t and l)\n    fp = sum(1 for s, l in zip(scores, labels) if s >= t and not l)\n    fn = sum(1 for s, l in zip(scores, labels) if s < t and l)\n    print(t, round(tp / (tp + fp), 3), round(tp / (tp + fn), 3))')]),
    ('Confusion matrix', '''
        TP = 45, FP = 5, FN = 15, TN = 935. Print accuracy, precision and recall rounded to 4 decimals.
    ''', 'tp, fp, fn, tn = 45, 5, 15, 935\nprint(round((tp + tn) / 1000, 4), round(tp / (tp + fp), 4), round(tp / (tp + fn), 4))', 'Standard definitions.'),
    ('Precision vs recall?', 'Precision: how many flagged cases are real. Recall: how many real cases are flagged.'))

M('m350-m05', {'m350.logistic': 'logistic regression', 'm350.small-nn': 'a small neural network from scratch', 'm350.attention': 'attention'})

L('Logistic regression', 20, ['m350.logistic'], [
    ('A linear classifier with probabilities', '''
        p(y = 1 | x) = σ(w·x + b), σ(z) = 1/(1 + e^{−z}). The decision boundary w·x + b = 0 is a line (plane).

        Train by minimising cross-entropy; the gradient is beautifully simple: (p − y)x.

        Coefficients are interpretable: each unit of xⱼ multiplies the odds by e^{wⱼ}.
    ''', 'Training on a separable problem', '''
        import math, random
        random.seed(4)
        data = [((random.gauss(2, 1), random.gauss(2, 1)), 1) for _ in range(100)] + [((random.gauss(-2, 1), random.gauss(-2, 1)), 0) for _ in range(100)]
        w, b = [0.0, 0.0], 0.0
        sig = lambda z: 1 / (1 + math.exp(-z))
        for _ in range(200):
            gw, gb = [0.0, 0.0], 0.0
            for (x1, x2), y in data:
                d = sig(w[0] * x1 + w[1] * x2 + b) - y
                gw = [gw[0] + d * x1, gw[1] + d * x2]
                gb += d
            w = [w[0] - 0.05 * gw[0] / 200, w[1] - 0.05 * gw[1] / 200]
            b -= 0.05 * gb / 200
        acc = sum((sig(w[0] * x1 + w[1] * x2 + b) > 0.5) == y for (x1, x2), y in data) / 200
        print([round(v, 3) for v in w], round(b, 3), acc)
    '''),
    ('Odds', '''
        Odds = p/(1 − p). log-odds = w·x + b, linear in x. A coefficient of 0.7 means each unit increase multiplies the odds by e^{0.7} ≈ 2.
    ''', 'Odds ratios', '''
        import math
        for w in (0.1, 0.7, -0.5):
            print(w, round(math.exp(w), 3))
    ''')],
    [P('σ(0)', 0.5, '1/(1 + 1).'),
     P('σ(2) (four decimals)', '1/(1+math.exp(-2))', '1/(1 + e⁻²).', tol=0.0001),
     P('Odds ratio (three decimals) for coefficient 0.7', 'math.exp(0.7)', 'e^w.', tol=0.0005),
     P('Gradient term (p − y) for p = 0.3, y = 1', -0.7, 'p − y.')],
    [('The logistic decision boundary is...', ['linear', 'always circular'], 0, ''),
     ('Logistic regression is trained by minimising...', ['cross-entropy', 'accuracy directly'], 0, '')],
    ('Pass/fail predictor', [
        ('Hours studied vs passed', 'import math\nhours = [0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6]\npassed = [0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1]\nsig = lambda z: 1 / (1 + math.exp(-z))\nw, b = 0.0, 0.0'),
        ('Fit, then P(pass) at 2 and 4 hours', 'for _ in range(20000):\n    gw = sum((sig(w * h + b) - y) * h for h, y in zip(hours, passed)) / 12\n    gb = sum(sig(w * h + b) - y for h, y in zip(hours, passed)) / 12\n    w, b = w - 0.1 * gw, b - 0.1 * gb\nprint(round(w, 3), round(b, 3), round(sig(w * 2 + b), 3), round(sig(w * 4 + b), 3))')]),
    ('Decision boundary', '''
        A model has w = (2, −1), b = 0.5. Print the predicted probability for x = (1, 3), rounded to 4 decimals.
    ''', 'import math\nz = 2 * 1 - 1 * 3 + 0.5\nprint(round(1 / (1 + math.exp(-z)), 4))', 'σ(w·x + b).'),
    ('Logistic regression gradient?', '(p − y)x: prediction minus label, times the input.'))

L('A small neural network from scratch', 24, ['m350.small-nn'], [
    ('Putting it together', '''
        A complete training loop:

        1. Initialise weights small and random (fixed seed)
        2. Forward pass → loss
        3. Backward pass → gradients
        4. Update with SGD/Adam
        5. Track training and **validation** loss; stop when validation stops improving

        Everything in deep learning frameworks is an optimised, automated version of this loop.
    ''', 'Fitting a curve with one hidden layer', '''
        import math, random
        random.seed(5)
        xs = [i / 20 * 2 * math.pi for i in range(21)]
        ys = [math.sin(x) for x in xs]
        H = 8
        W1 = [random.uniform(-1, 1) for _ in range(H)]
        B1 = [random.uniform(-1, 1) for _ in range(H)]
        W2 = [random.uniform(-1, 1) for _ in range(H)]
        b2 = 0.0
        eta = 0.01
        for epoch in range(3000):
            for x, y in zip(xs, ys):
                h = [math.tanh(W1[j] * x + B1[j]) for j in range(H)]
                p = sum(W2[j] * h[j] for j in range(H)) + b2
                d = 2 * (p - y)
                for j in range(H):
                    dh = d * W2[j] * (1 - h[j] ** 2)
                    W2[j] -= eta * d * h[j]
                    W1[j] -= eta * dh * x
                    B1[j] -= eta * dh
                b2 -= eta * d
        mse = sum((sum(W2[j] * math.tanh(W1[j] * x + B1[j]) for j in range(H)) + b2 - y) ** 2 for x, y in zip(xs, ys)) / len(xs)
        print(round(mse, 4))
    '''),
    ('Initialisation and scaling', '''
        - Scale inputs to similar ranges (e.g. mean 0, std 1)
        - Initialise weights with variance ~1/fan_in (Xavier/He) so activations neither vanish nor explode
        - Never initialise all weights equal: every neuron would learn the same thing (symmetry)
    ''', 'Activation scale through layers', '''
        import random, math
        random.seed(6)
        def depth_std(scale, layers=10, width=100):
            x = [random.gauss(0, 1) for _ in range(width)]
            for _ in range(layers):
                W = [[random.gauss(0, scale / math.sqrt(width)) for _ in range(width)] for _ in range(width)]
                x = [math.tanh(sum(w * v for w, v in zip(row, x))) for row in W]
            return round(math.sqrt(sum(v * v for v in x) / width), 4)
        print(depth_std(0.5), depth_std(1.0), depth_std(3.0))
    ''')],
    [P('Xavier std (four decimals) for fan_in = 100: 1/√fan_in', 0.1, '1/10.', tol=0.0001),
     P('tanh derivative at 0', 1, '1 − tanh² 0.'),
     P('Parameters in a 1 → 8 → 1 network', 25, '8 + 8 + 8 + 1.')],
    [('Why not initialise all weights to the same value?', ['Every neuron would learn the same thing', 'It is too slow'], 0, ''),
     ('When should training stop?', ['When validation loss stops improving', 'When training loss is 0'], 0, '')],
    ('Classifier on a ring', [
        ('Points inside vs outside a circle: not linearly separable', 'import math, random\nrandom.seed(7)\npts = []\nfor _ in range(300):\n    x, y = random.uniform(-2, 2), random.uniform(-2, 2)\n    pts.append(((x, y), 1 if x * x + y * y < 1.5 else 0))\nH = 6\nW1 = [[random.uniform(-1, 1), random.uniform(-1, 1)] for _ in range(H)]\nB1 = [0.0] * H\nW2 = [random.uniform(-1, 1) for _ in range(H)]\nb2 = 0.0\nsig = lambda z: 1 / (1 + math.exp(-max(-60, min(60, z))))'),
        ('Train and report accuracy', 'for _ in range(300):\n    for (x, y), t in pts:\n        h = [math.tanh(W1[j][0] * x + W1[j][1] * y + B1[j]) for j in range(H)]\n        p = sig(sum(W2[j] * h[j] for j in range(H)) + b2)\n        d = p - t\n        for j in range(H):\n            dh = d * W2[j] * (1 - h[j] ** 2)\n            W2[j] -= 0.05 * d * h[j]\n            W1[j][0] -= 0.05 * dh * x\n            W1[j][1] -= 0.05 * dh * y\n            B1[j] -= 0.05 * dh\n        b2 -= 0.05 * d\nacc = sum((sig(sum(W2[j] * math.tanh(W1[j][0] * x + W1[j][1] * y + B1[j]) for j in range(H)) + b2) > 0.5) == t for (x, y), t in pts) / len(pts)\nprint(acc > 0.9)')]),
    ('Standardise inputs', '''
        Print the standardised values (x − mean)/std (population std) of [10, 20, 30, 40], rounded to 4 decimals.
    ''', 'import statistics as st\nxs = [10, 20, 30, 40]\nm, s = st.mean(xs), st.pstdev(xs)\nprint([round((x - m) / s, 4) for x in xs])', 'Mean 25, std √125.'),
    ('The training loop?', 'Forward pass, loss, backward pass, update, while watching validation loss.'))

L('Attention', 22, ['m350.attention'], [
    ('Looking up by similarity', '''
        Attention lets each position gather information from others, weighted by relevance:

        Attention(Q, K, V) = softmax(QKᵀ/√d) V.

        - Queries Q ask "what am I looking for?"
        - Keys K say "what do I contain?"
        - Values V are what gets passed along

        Scaling by √d keeps dot products from growing with dimension and saturating the softmax. Stacks of attention layers are the core of transformer language models.
    ''', 'Single-query attention', '''
        import math
        q = [1.0, 0.0]
        K = [[1.0, 0.0], [0.0, 1.0], [0.7, 0.7]]
        V = [[10.0], [20.0], [30.0]]
        d = 2
        scores = [sum(a * b for a, b in zip(q, k)) / math.sqrt(d) for k in K]
        m = max(scores)
        w = [math.exp(s - m) for s in scores]
        w = [x / sum(w) for x in w]
        print([round(x, 4) for x in w], round(sum(wi * v[0] for wi, v in zip(w, V)), 4))
    '''),
    ('Self-attention and masking', '''
        In **self-attention**, Q, K and V all come from the same sequence (through learned matrices). For text generation, a **causal mask** stops a position from looking at later positions: future scores are set to −∞ before the softmax.

        Cost grows with the square of the sequence length: why long contexts are expensive.
    ''', 'Causal mask', '''
        import math
        scores = [[0.5, 0.1, 0.9], [0.2, 0.8, 0.4], [0.3, 0.3, 0.6]]
        out = []
        for i, row in enumerate(scores):
            masked = [s if j <= i else -math.inf for j, s in enumerate(row)]
            m = max(masked)
            e = [math.exp(s - m) if s != -math.inf else 0.0 for s in masked]
            out.append([round(v / sum(e), 3) for v in e])
        print(out)
    ''')],
    [P('Attention scale factor (four decimals) for d = 64', 8, '√64.', tol=0.0001),
     P('Score pairs for a 1000-token sequence (millions)', 1, '1000².'),
     P('Weight on the only visible token at position 0 under a causal mask', 1, 'Softmax of one score.')],
    [('Attention weights come from...', ['softmax of query-key similarities', 'random choice'], 0, ''),
     ('A causal mask prevents...', ['looking at future positions', 'looking at the past'], 0, '')],
    ('Self-attention layer', [
        ('Three tokens with 2-d embeddings and projection matrices', 'import math\nX = [[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]]\nWq = [[1.0, 0.5], [0.0, 1.0]]\nWk = [[0.5, 0.0], [1.0, 1.0]]\nWv = [[1.0, 0.0], [0.0, 2.0]]\nproj = lambda x, W: [sum(x[i] * W[i][j] for i in range(2)) for j in range(2)]\nQ = [proj(x, Wq) for x in X]\nK = [proj(x, Wk) for x in X]\nV = [proj(x, Wv) for x in X]'),
        ('Attention output for every token', 'out = []\nfor q in Q:\n    s = [sum(a * b for a, b in zip(q, k)) / math.sqrt(2) for k in K]\n    m = max(s)\n    w = [math.exp(v - m) for v in s]\n    w = [v / sum(w) for v in w]\n    out.append([round(sum(w[t] * V[t][j] for t in range(3)), 4) for j in range(2)])\nprint(out)')]),
    ('Weights', '''
        Scores [2.0, 0.0, 1.0] for three keys. Print the attention weights (softmax) rounded to 4 decimals.
    ''', 'import math\ns = [2.0, 0.0, 1.0]\ne = [math.exp(v - 2.0) for v in s]\nprint([round(v / sum(e), 4) for v in e])', 'Stable softmax.'),
    ('Attention formula?', 'softmax(QKᵀ/√d)V: a weighted average of values, weighted by query-key similarity.'))
