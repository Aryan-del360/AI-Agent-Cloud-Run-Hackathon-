from agents.base_agent import BaseAgent
from utils.api_wrappers import generate_video_with_veo

class VideoCreationSubAgent(BaseAgent):
    """
    Sub-agent responsible for generating promo videos.
    """
    def execute(self, product_description: str, campaign_narrative: str, creative_instructions: str = "") -> dict:
        """
        Generates a short-form promo video.

        Args:
            product_description (str): Description of the product.
            campaign_narrative (str): The narrative or mood of the campaign.
            creative_instructions (str): Additional creative instructions.

        Returns:
            dict: A dictionary containing the generated video URL.
        """
        video_url = generate_video_with_veo(product_description, campaign_narrative, creative_instructions)
        return {"video_url": video_url}
