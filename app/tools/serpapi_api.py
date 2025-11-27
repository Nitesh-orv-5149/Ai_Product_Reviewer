from serpapi import GoogleSearch
from app.core.backend_logger import logger

from rich.pretty import Pretty
from rich import print

from app.configs import serpapi_api_key

def serp_search(is_page_token: bool, query: str, num: int=1):
    """ searches for noraml google results """
    try:
        logger.info(f"SerpAPI google searching: {query}")
        
        params = {
            "engine" : "google",
            "q" : query,
            "api_key" : serpapi_api_key,
            "num" : num, 
        }
        
        if is_page_token:
            params["json_restrictor"] = "organic_results"
        
        search = GoogleSearch(params)
        results = search.get_dict()
        
        logger.info("got response from serpapi google search")
        return results
    
    except:
        logger.error("Serpapi google search fetching failed")
        return {"error" : "Serpapi google search fetching failed"}
    
    
def serp_search_shopping(query: str):
    """ searches for product page token """
    try:
        logger.info(f"SerpAPI shopping api searching: {query}")
        
        params = {
            "engine" : "google_shopping",
            "q" : query,
            "api_key" : serpapi_api_key,
            "location" : "India",
            "json_restrictor" : "shopping_results[0:5].{position, title, price, immersive_product_page_token}",
        }
        
        search = GoogleSearch(params)
        results = search.get_dict()
        
        logger.info("got response from serpapi shopping")
        return results["shopping_results"]
    
    except:
        logger.error("Serpapi shopping api fetching failed")
        return {"error" : "Serpapi shopping api fetching failed"}


def serp_product_search(page_token: str):
    """ searches immersive product details """
    try:
        logger.info(f"SerpAPI searching Product: {page_token}")
        
        params = {
            "engine" : "google_immersive_product",
            "page_token" : page_token,
            "api_key" : serpapi_api_key,
            "json_restrictor" : """product_results.{title, brand, reviews, 
                                rating, critic_ratings, price_range, stores[0:3].{name, logo, link, rating, reviews, details_and_offers, price}, 
                                about_the_product, top_insights.{title, subtitle, items[0:3].{key_point, snippet, pros, cons, user}}, reviews_images[0:3], 
                                user_reviews[0:3].{title, text, user_name, rating}, discussions_and_forums[0:3],{title, link}}""",
        }
        
        search = GoogleSearch(params)
        product_results = search.get_dict()
        
        logger.info("got product results from serpapi")
        return product_results
    
    except:
        logger.error("Serpapi fetching failed immersive product results")
        return {"error" : "Serpapi fetching failed immersive product results"}
    
    
# page_token = serp_search_shopping(query="boat airdopes 141")
# product_search_results = serp_product_search(page_token = page_token)
# print(product_search_results)

user_product_query = input("Give your product name: ")
product_list = serp_search_shopping(query= user_product_query)
print(product_list)
user_selected_index = int(input("Specify your product among these: "))
selected_product_token = product_list[user_selected_index - 1]["immersive_product_page_token"]
product_immersive_result = serp_product_search(page_token= selected_product_token)
print(product_immersive_result)