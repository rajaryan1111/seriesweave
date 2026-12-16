import math
import unittest

from seriesweave.neural import WIDTH, gradient, network


class NetworkTests(unittest.TestCase):
    def test_reference(self):
        x = (0.3,) * 7
        w = [0.0] * WIDTH
        self.assertEqual(network(w)(x), 0.5)
        w[-1] = math.log(3)
        self.assertAlmostEqual(network(w)(x), 0.75)
        self.assertAlmostEqual(gradient(w, [(x, 1)])[-1], -0.25)

    def test_all_derivatives(self):
        w = [math.sin(i) / 3 for i in range(WIDTH)]
        data = [((0.1,) * 7, 0), ((0.2, 0.1, 0.3, 0.7, 1.0, 0.0, 0.2), 1)]

        def loss(v):
            p = network(v)
            return -sum(math.log(p(x) if y else 1 - p(x)) for x, y in data) / len(data)

        for i, d in enumerate(gradient(w, data)):
            plus = w.copy()
            minus = w.copy()
            plus[i] += 1e-6
            minus[i] -= 1e-6
            self.assertAlmostEqual((loss(plus) - loss(minus)) / 2e-6, d, places=7)

    def test_neural_gate(self):
        from seriesweave.neural import train
        from seriesweave.qualification import digest, encode, evaluate, prepare

        prior = evaluate(
            prepare(),
            "714435c59d13fc1c4963c2f54248389404529f8b2b87b6b9af469cfd13b9ef1f",
        )["scores"]["linear"]
        result = evaluate(
            prepare(train, network, "neural"),
            "a8386c27db3b1087961583a331c72f3ddee0c26cc953e9487cec11aa21dd53de",
            network,
            prior,
        )
        self.assertEqual(
            digest(encode(result)),
            "1c59c87f23e75a03519022412b02e0c07a4a59d2e25b04ca053b21b01f293d81",
        )
        self.assertEqual(result["decision"], "rejected")
