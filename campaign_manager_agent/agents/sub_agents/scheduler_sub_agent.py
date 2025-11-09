from agents.base_agent import BaseAgent
from utils.api_wrappers import schedule_post

class SchedulerSubAgent(BaseAgent):
    """
    Sub-agent responsible for scheduling campaign launches.
    """
    def execute(self, campaign_plan: dict) -> dict:
        """
        Plans and schedules campaign launches.

        Args:
            campaign_plan (dict): A dictionary containing the campaign plan.
                Expected keys:
                - 'content_assets' (dict): from ContentGenerationAgent
                - 'platforms' (list)
                - 'schedule_time' (str)

        Returns:
            dict: A dictionary containing the schedule IDs.
        """
        schedule_ids = []
        for platform in campaign_plan['platforms']:
            content_to_post = self._get_content_for_platform(platform, campaign_plan['content_assets'])
            if content_to_post:
                schedule_id = schedule_post(platform, content_to_post, campaign_plan['schedule_time'])
                schedule_ids.append({platform: schedule_id})
        
        return {"schedule_ids": schedule_ids}

    def _get_content_for_platform(self, platform: str, assets: dict) -> str:
        """
        Selects the appropriate content for a given platform from the available assets.
        """
        if "image_url" in assets and platform in ["instagram", "facebook"]:
            return f"Image post: {assets['image_url']} with caption: {assets.get('caption', '')}"
        if "video_url" in assets and platform in ["instagram", "facebook", "youtube", "reels"]:
            return f"Video post: {assets['video_url']} with caption: {assets.get('caption', '')}"
        if "caption" in assets:
            return assets["caption"]
        return ""
