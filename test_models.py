import logging
import unittest
from tests.factories import ProductFactory 
from service.models import Product         

class TestProductModel(unittest.TestCase):
   

    def test_list_all_products(self):
       
       
        products = Product.all()
        self.assertEqual(products, [])

        for _ in range(5):
            product = ProductFactory()
            product.create()


        products = Product.all()

        
        self.assertEqual(len(products), 5)
        logging.debug(f"Total products found: {len(products)}")
