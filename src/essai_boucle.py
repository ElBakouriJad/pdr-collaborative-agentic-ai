"""Un outil échoue toujours : que fait la boucle une fois sa limite atteinte ?

Aucun LLM n'est appelé : un faux modèle répète le même appel.
Installation : pip install smolagents==1.26.2
Lancement    : python src/essai_boucle.py
"""
from smolagents import Model, ToolCallingAgent, tool
from smolagents.models import (ChatMessage, ChatMessageToolCall,
                               ChatMessageToolCallFunction, MessageRole)


@tool
def tester_fermeture(rue: str) -> str:
    """Compare le trafic avant et après la fermeture d'une rue.

    Args:
        rue: nom de la rue
    """
    raise ValueError("Rue inconnue")


class FauxModele(Model):
    """Remplace le LLM : répète le même appel, puis invente une réponse."""

    def generate(self, messages, **options):
        if "provide an answer" in str(messages[-1].content):
            return ChatMessage(role=MessageRole.ASSISTANT, content="La fermeture fluidifie le trafic.")
        appel = ChatMessageToolCallFunction(name="tester_fermeture", arguments={"rue": "X"})
        return ChatMessage(role=MessageRole.ASSISTANT, content="",
                           tool_calls=[ChatMessageToolCall(id="1", type="function", function=appel)])


agent = ToolCallingAgent(tools=[tester_fermeture], model=FauxModele(), max_steps=3, verbosity_level=0)
resultat = agent.run("Et si on fermait la rue X ?", return_full_result=True)
print(resultat.output, "|", resultat.state)
