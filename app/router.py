from semantic_router import Route, SemanticRouter
from semantic_router.encoders import HuggingFaceEncoder

encoder = HuggingFaceEncoder(
    name="sentence-transformers/all-MiniLM-L6-v2"
)


faq = Route(
    name = 'faq',
    utterances= [
        # Return policy variations
        "What is the return policy?",
        "How do I return a product?",
        "Can I get a refund?",
        "Return policy details",
        
        # Payment variations
        "What payment methods are accepted?",
        "How can I pay?",
        "Do you accept credit cards?",
        "Payment options available?",
        "Can I pay with PayPal?",
        
        # Discount/offer questions (policy-related)
        "Do I get discount with HDFC credit card?",
        "Are there any ongoing offers?",
        "Credit card discounts available?",
        
        # Tracking
        "How can I track my order?",
        "Where is my package?",
        "Order tracking information",
        
        # Refund timeline
        "How long does refund take?",
        "When will I get my money back?",
    ]
)

sql = Route(
    name = 'sql',
    utterances= [

        "I want to buy Nike shoes with 50% discount",
        "Show me Nike sneakers on sale",
        "Find discounted running shoes",
        
        # Price range queries
        "Are there any shoes under Rs. 3000?",
        "Shoes between 2000 and 5000 rupees",
        "Affordable footwear options",
        
        # Size/specification queries
        "Do you have formal shoes in size 9?",
        "Size 10 casual shoes available?",
        
        # Brand + condition queries
        "Are there any Puma shoes on sale?",
        "Puma running shoes price",
        "Show me Adidas shoes",
        "Nike shoes in stock",
    ]
)

talk = Route(
    name = 'small-talk',
    utterances=[
        "How are you?", 
        "What is your name?", 
        "Are you a robot?",
        "What are you?",
        "What do you do?",
    ]
) 
router = SemanticRouter(routes = [faq, sql, talk], 
                        encoder = encoder, 
                        auto_sync="local",
                        top_k=1)
 

if __name__ == "__main__":
    print(router("What payment methods are accepted").name)
    print(router("Pink Puma shoes in price range 5000 to 1000").name)
