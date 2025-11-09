from agents.base_agent import BaseAgent
from utils.api_wrappers import generate_image_with_imagen

class AdImageSubAgent(BaseAgent):
    """
    Sub-agent responsible for generating ad images.
    """
    def execute(self, product_details: dict, campaign_theme: str, creative_instructions: str = "") -> dict:
        """
        Generates a visually compelling product image.

        Args:
            product_details (dict): Details about the product.
            campaign_theme (str): The theme of the campaign.
            creative_instructions (str): Additional creative instructions.

        Returns:
            dict: A dictionary containing the generated image URL.
        """
        image_url = generate_image_with_imagen(product_details, campaign_theme, creative_instructions)
        return {"image_url": image_url}
