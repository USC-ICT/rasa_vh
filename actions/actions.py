from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet


class ActionDoSufficientFunds(Action):
    def name(self) -> Text:
        return "action_do_sufficient_funds"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        # hard-coded balance for tutorial purposes. in production this
        # would be retrieved from a database or an API
        return [SlotSet("conv_status", True)]


class ActionSetConvActive(Action):
    def name(self) -> Text:
        return "action_set_conv_active"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        print('Setting conv_status slot to True')
        return [SlotSet("conv_status", True)]

class ActionSetConvInactive(Action):

    def name(self) -> Text:
        return "action_set_conv_inactive"

    def run(self, dispatcher, tracker, domain):
        print('Resetting conv_status slot to False')
        return [SlotSet("conv_status", False)]

