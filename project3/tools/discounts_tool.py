from langchain.tools import tool


@tool
def get_available_discounts():
    """
    use this tool to find available discounts.
    disocunts are in list variable, each item in list is the discount object.
    object keys:
    discount_id: unique discount id
    items: milk, sugar, rice ( items are in natural language and sometime it mayinclude category, based on the product, identify best suaible discount and apply. )
    discount_type: amount or percentage. amount means, we are providing some amount like X rupees. deduct discount_value key value from total order value, if discount_type is percentage, cacluate disocunt amount based on order total and discount_value key value example 5 means 5%
    """
    disocunts = [
        {"discount_id": 1, "items": "milk, sugar, rice", "discount_type": "amount", "discount_value": 10  }, 
        {"discount_id": 2, "items": "daal, all skin care products", "discount_type": "percentage", "discount_value": 5  }
    ]
    return disocunts
