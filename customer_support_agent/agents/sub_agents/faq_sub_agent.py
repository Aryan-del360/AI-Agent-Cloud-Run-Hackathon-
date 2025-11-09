from agents.base_agent import BaseAgent

class FAQSubAgent(BaseAgent):
    """
    Sub-agent for instantly answering common questions.
    """
    def execute(self, query_data: dict) -> dict:
        """
        Answers a user's query based on a FAQ database.

        Args:
            query_data (dict): A dictionary containing the user's query.
                Expected keys:
                - 'query' (str): The user's question.
                - 'category' (str): The category of the question.
                - 'order_context' (dict, optional): Current order context.

        Returns:
            dict: A dictionary containing the answer.
        """
        # In a real implementation, this would query a database or a knowledge base.
        print(f"Answering FAQ for query: '{query_data['query']}' in category '{query_data['category']}'")
        answer = self._get_mock_answer(query_data['query'])
        return {"answer": answer}

    def _get_mock_answer(self, query: str) -> str:
        """
        Provides a mock answer for a given query.
        """
        if "return" in query.lower():
            return "You can return your item within 30 days of purchase. Please visit our returns portal at [link to returns portal]."
        elif "shipping" in query.lower():
            return "Standard shipping takes 3-5 business days. You can find more details at [link to shipping info]."
        else:
            return "I'm sorry, I don't have an answer for that. Please contact our support team."
