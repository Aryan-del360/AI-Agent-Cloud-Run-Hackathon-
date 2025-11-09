from agents.base_agent import BaseAgent
from agents.sub_agents.faq_sub_agent import FAQSubAgent
from agents.sub_agents.complaint_ticket_sub_agent import ComplaintTicketSubAgent
from agents.sub_agents.feedback_collection_sub_agent import FeedbackCollectionSubAgent

class CustomerSupportAgent(BaseAgent):
    """
    Agent for delivering fast, helpful, and omnichannel after-sales support.
    """
    def __init__(self):
        self.faq_agent = FAQSubAgent()
        self.complaint_agent = ComplaintTicketSubAgent()
        self.feedback_agent = FeedbackCollectionSubAgent()

    def execute(self, support_request: dict) -> dict:
        """
        Coordinates with sub-agents to handle a customer support request.

        Args:
            support_request (dict): A dictionary containing the support request details.
                Expected keys:
                - 'type' (str): 'faq', 'complaint', or 'feedback'
                - 'data' (dict): The data for the specific request type.

        Returns:
            dict: A dictionary containing the results of the operation.
        """
        request_type = support_request.get('type')
        results = {}

        if request_type == 'faq':
            print("--- Coordinating with FAQ Sub-Agent ---")
            results = self.faq_agent.execute(support_request['data'])
            print("------------------------------------")
        
        elif request_type == 'complaint':
            print("--- Coordinating with Complaint/Ticket Sub-Agent ---")
            results = self.complaint_agent.execute(support_request['data'])
            print("-------------------------------------------------")

        elif request_type == 'feedback':
            print("--- Coordinating with Feedback Collection Sub-Agent ---")
            results = self.feedback_agent.execute(support_request['data'])
            print("----------------------------------------------------")
        
        else:
            print(f"Invalid support request type: {request_type}")

        return results
