import unittest

import torch

from quant import dequantize, pack4, quantize, quantized_copy, size_in_bytes, unpack4
from solutions import max_conversations, quantize_asymmetric, weight_gigabytes


class QuantTest(unittest.TestCase):
    def test_error_is_at_most_half_a_step(self):
        torch.manual_seed(0)
        weights = torch.randn(8, 16)
        for bits in (8, 4):
            integers, scale = quantize(weights, bits)
            self.assertLessEqual(((dequantize(integers, scale) - weights).abs() / scale).max().item(), 0.5 + 1e-4)

    def test_pack_round_trip(self):
        for shape in ((4, 6), (3, 5)):
            integers, _ = quantize(torch.randn(shape), 4)
            self.assertTrue(torch.equal(unpack4(pack4(integers), integers.shape), integers))

    def test_size_and_copy(self):
        model = torch.nn.Linear(100, 10)
        before = model.weight.clone()
        self.assertEqual(size_in_bytes(model, 32), 1010 * 4)
        self.assertEqual(size_in_bytes(model, 8), 1000 + 10 * 4 + 10 * 4)
        self.assertFalse(torch.equal(quantized_copy(model, 4).weight, before))
        self.assertTrue(torch.equal(model.weight, before))

    def test_solutions(self):
        self.assertEqual(weight_gigabytes(8e9, 16), 16)
        self.assertEqual(max_conversations(24, 8e9, 16, 0.5), 11)
        self.assertEqual(max_conversations(8, 8e9, 16, 0.5), 0)
        values = torch.linspace(2.0, 4.0, 50)
        integers, scale, low = quantize_asymmetric(values)
        self.assertLessEqual((integers * scale + low - values).abs().max().item(), scale.item() / 2 + 1e-6)


if __name__ == "__main__":
    unittest.main()
