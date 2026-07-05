import unittest

from app import validate_sql


class TestSQLValidation(unittest.TestCase):

    def test_allows_select_query(self):
        query = "SELECT category, SUM(quantity * price) FROM sales GROUP BY category;"
        self.assertTrue(validate_sql(query))

    def test_blocks_delete_query(self):
        query = "DELETE FROM sales;"
        self.assertFalse(validate_sql(query))

    def test_blocks_drop_query(self):
        query = "DROP TABLE sales;"
        self.assertFalse(validate_sql(query))

    def test_blocks_update_query(self):
        query = "UPDATE sales SET price = 0;"
        self.assertFalse(validate_sql(query))

    def test_blocks_insert_query(self):
        query = "INSERT INTO sales(product) VALUES ('Test');"
        self.assertFalse(validate_sql(query))


if __name__ == "__main__":
    unittest.main()
