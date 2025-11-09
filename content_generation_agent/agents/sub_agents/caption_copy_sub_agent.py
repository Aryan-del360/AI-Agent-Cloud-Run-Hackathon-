from agents.base_agent import BaseAgent
from utils.api_wrappers import generate_text_with_gemini

class CaptionCopySubAgent(BaseAgent):
    """
    Sub-agent responsible for writing captions and copy.
    """
    def execute(self, product_info: str, campaign_intent: str, audience: str, campaign_cta: str) -> dict:
        """
        Writes catchy captions, web copy, product descriptions, and promotional text.

        Args:
            product_info (str): Information about the product.
            campaign_intent (str): The intent of the campaign.
            audience (str): The target audience.
            campaign_cta (str): The call to action for the campaign.

        Returns:
            dict: A dictionary containing the generated text.
        """
        prompt = (
            f"Create a marketing caption for the following product: {product_info}. "
            f"The campaign intent is '{campaign_intent}' targeting '{audience}'. "
            f"The call to action is '{campaign_cta}'."
        )
        
        # In a real scenario, you might tailor the prompt further based on the channel.
        # For this example, we'll use a generic prompt.
        
        generated_text = generate_text_with_gemini(prompt)
        
        return {"caption": generated_text}
