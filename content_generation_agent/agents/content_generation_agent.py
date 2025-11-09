from agents.base_agent import BaseAgent
from agents.sub_agents.ad_image_sub_agent import AdImageSubAgent
from agents.sub_agents.video_creation_sub_agent import VideoCreationSubAgent
from agents.sub_agents.caption_copy_sub_agent import CaptionCopySubAgent
from orchestrator.event_bus import EventBus # Import EventBus

class ContentGenerationAgent(BaseAgent):
    """
    Agent for creating engaging marketing content.
    """
    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus
        self.image_agent = AdImageSubAgent()
        self.video_agent = VideoCreationSubAgent()
        self.caption_agent = CaptionCopySubAgent()

    def execute(self, campaign_brief: dict) -> dict:
        """
        Coordinates with sub-agents to generate content based on a campaign brief.
        This method also acts as an event handler for 'campaign_brief_received'.

        Args:
            campaign_brief (dict): A dictionary containing the campaign details.
                Expected keys:
                - 'product_type' (str)
                - 'goal' (str)
                - 'audience' (str)
                - 'platforms' (list)
                - 'product_details' (dict)
                - 'campaign_theme' (str)
                - 'creative_instructions' (str, optional)
                - 'generate_image' (bool, optional)
                - 'generate_video' (bool, optional)
                - 'generate_caption' (bool, optional)


        Returns:
            dict: A dictionary containing the links to the generated assets.
        """
        print(f"✍️  Content Generation Agent: Received campaign brief for '{campaign_brief.get('campaign_theme')}'")
        generated_assets = {}
        
        creative_instructions = campaign_brief.get('creative_instructions', '')

        if campaign_brief.get('generate_image'):
            print("--- Coordinating with Ad Image Sub-Agent ---")
            image_assets = self.image_agent.execute(
                product_details=campaign_brief['product_details'],
                campaign_theme=campaign_brief['campaign_theme'],
                creative_instructions=creative_instructions
            )
            generated_assets.update(image_assets)
            print("--------------------------------------------")


        if campaign_brief.get('generate_video'):
            print("--- Coordinating with Video Creation Sub-Agent ---")
            video_assets = self.video_agent.execute(
                product_description=campaign_brief['product_details'].get('description', ''),
                campaign_narrative=campaign_brief['campaign_theme'],
                creative_instructions=creative_instructions
            )
            generated_assets.update(video_assets)
            print("----------------------------------------------")

        if campaign_brief.get('generate_caption'):
            print("--- Coordinating with Caption/Copy Sub-Agent ---")
            caption_assets = self.caption_agent.execute(
                product_info=campaign_brief['product_details'].get('description', ''),
                campaign_intent=campaign_brief['goal'],
                audience=campaign_brief['audience'],
                campaign_cta="Learn More" # Example CTA
            )
            generated_assets.update(caption_assets)
            print("----------------------------------------------")

        print(f"✍️  Content Generation Agent: Finished generating assets. Publishing 'content_generated' event.")
        self.event_bus.publish("content_generated", generated_assets)
        return generated_assets
