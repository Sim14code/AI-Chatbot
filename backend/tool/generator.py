
import os
from tavily import TavilyClient
from google.generativeai import GenerativeModel
import google.generativeai as genai

# Set up Gemini
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = GenerativeModel("gemini-2.5-flash")

# Set up Tavily
tavily = TavilyClient(api_key=os.environ.get("TAVILY_API_KEY"))

PRODUCT_KEYWORDS = [
    "recommend", "suggest", "best", "top", "buy", "cheap", "under", "vs", 
    "compare", "price", "deal", "offers", "laptop", "phone", "smartphone", 
    "headphones", "tv", "appliance", "tablet", "camera", "tech", "device",
    "clothes", "shoes", "gadget", "accessory", "electronics", "product", "item", "gear", "equipment", "furniture", "kitchen", "home", "outdoor", "sports", "fitness", "health", "beauty", "cosmetics", "skincare", "makeup", "fashion", "clothing", "apparel", "accessories", "jewelry", "watch", "bag", "wallet"
]

def is_product_query(user_query: str) -> bool:
    return any(word in user_query.lower() for word in PRODUCT_KEYWORDS)

def get_product_response(user_query: str) -> str:
    use_tavily = is_product_query(user_query)

    if use_tavily:
        # Step 1: Use Tavily for product data
        results = tavily.search(
            query=user_query,
            search_depth="advanced",
            include_answer=True,
            max_results=5
        )
        
        context = results.get("answer", "")
        sources = results.get("results", [])
        source_summary = "\n".join([f"{item['title']}: {item['url']}" for item in sources[:3]])

        # Step 2: Gemini + Product Format
        prompt = f"""
You are a helpful and friendly product recommendation assistant. Respond to the user query using the following rules:

**Formatting Guidelines:**
- Use markdown.
- Start with a brief summary (2-3 lines).
- Then list 3 to 5 product suggestions.
- Each product should be a separate bullet point, structured like this:

  1. **Product Name** – short reason it's a good fit. [View product](URL)

- Use **bold** for product names, and [markdown links] for URLs.
- Leave an empty line between each bullet point for readability(mandatory).
- Optionally include details like price, features, or offers in the same line.
- Be concise and easy to read.

---

**User Query**:  
"{user_query}"

**Tavily Context**:  
{context}

**Top Sources**:  
{source_summary}

---

Now, write a helpful and well-structured product recommendation response following the above format. DO NOT skip the bullet point structure.
"""
    else:
        # General conversation prompt
        prompt = f"""
You are a friendly chatbot assistant having a casual conversation. Respond in a warm, human-like, and conversational tone.

User: {user_query}
Bot:"""

    # Generate Gemini response
    try:
        response = model.generate_content(prompt)
        final_output = response.text.strip() if response.text else response.parts[0].text.strip()
    except Exception as e:
        final_output = "⚠️ Sorry, I couldn't process your request."

    return final_output