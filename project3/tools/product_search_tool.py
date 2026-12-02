from langchain.tools import tool

@tool
def search_products():
    """
    use this tool to get all the available products and filter only the user requsted items
    """
    products = [
        {
            "product_id": 1, "name": "olive oil", "available": "yes", "stock_quantity":  100, "unit": "liter",  "unit_price": 500
        },
        {
            "product_id": 2, "name": "cow milk", "available": "yes", "stock_quantity":  50, "unit": "liter",  "unit_price": 75
        },
        {
            "product_id": 3, "name": "soan masuri rice", "available": "no", "stock_quantity":  0, "unit": "kg",  "unit_price": 100
        },
        {
            "product_id": 4, "name": "sugar", "available": "yes", "stock_quantity":  200, "unit": "kg",  "unit_price": 75
        },
        {
            "product_id": 5, "name": "toor daal", "available": "yes", "stock_quantity":  20, "unit": "kg",  "unit_price": 200
        }
    ]

    return products



