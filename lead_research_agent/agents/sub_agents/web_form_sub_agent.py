from ..base_agent import BaseAgent

class WebFormSubAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            agent_name="Web Form Sub-Agent",
            task="Collect and process lead info from website forms, popups, and landing pages."
        )

    def perform_task(self, form_submission: dict, traffic_analytics: dict = None):
        """
        Collects and processes lead info from website forms.

        Args:
            form_submission (dict): Data from the form (e.g., name, email, phone, interest).
            traffic_analytics (dict, optional): Traffic analytics data. Defaults to None.

        Returns:
            str: A status message indicating the result.
        """
        print(f"[{self.agent_name}] Processing web form submission...")

        # 1. Validate and process form submission
        name = form_submission.get("name")
        email = form_submission.get("email")
        interest = form_submission.get("interest")

        if not email:
            return "Lead processing failed: Email is missing."

        # 2. Logic to create a new lead entry in a CRM
        # Example: crm.create_lead(name=name, email=email, interest=interest)
        print(f"  - Creating new lead entry for {email} in CRM.")

        # 3. Flag high-value interest
        # Example: if interest in ["request info", "downloaded catalogue"]:
        if interest and interest.lower() in ["request consultation", "request info", "downloaded catalogue"]:
            print(f"  - Flagging high-value interest for {email}: {interest}")
            # Example: crm.add_tag(email, "high-value")

        # 4. Return a success message
        return f"Successfully processed and created new lead for {email}."
