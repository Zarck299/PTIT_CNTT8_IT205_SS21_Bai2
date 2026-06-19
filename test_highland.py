import unittest

from highland import (
    calculate_total,
    add_to_order,
    InvalidQuantityError
)


class TestHighlandsPOS(unittest.TestCase):
    """
    Unit tests for Highlands POS.
    """

    def test_calculate_total(self):
        mock_order = [
            {
                "price": 35000,
                "quantity": 2
            },
            {
                "price": 55000,
                "quantity": 1
            }
        ]

        result = calculate_total(
            mock_order
        )

        self.assertEqual(
            result,
            125000
        )

    def test_invalid_quantity(self):
        with self.assertRaises(
            InvalidQuantityError
        ):
            add_to_order(
                [],
                "P1",
                -1
            )


if __name__ == "__main__":
    unittest.main()