"""Même essai que essai_boucle.py, avec l'outil logiciel d'OpenAI.

Aucun LLM n'est appelé : un faux modèle répète le même appel.
Installation : pip install openai-agents==0.30.0
Lancement    : python src/essai_boucle_openai.py
"""
from agents import (Agent, MaxTurnsExceeded, Model, ModelResponse, RunConfig, Runner,
                    Usage, function_tool)
from openai.types.responses import ResponseFunctionToolCall


@function_tool
def tester_fermeture(rue: str) -> str:
    """Compare le trafic avant et après la fermeture d'une rue."""
    raise ValueError("Rue inconnue")


class FauxModele(Model):
    """Remplace le LLM : affiche ce qu'il reçoit de l'outil, puis répète le même appel."""

    tour = 0

    async def get_response(self, system_instructions, input, *args, **options):
        self.tour += 1
        if isinstance(input, list) and input[-1].get("type") == "function_call_output":
            print(f"Tour {self.tour}, message reçu de l'outil : {input[-1]['output']}")
        appel = ResponseFunctionToolCall(type="function_call", name="tester_fermeture",
                                         arguments='{"rue": "X"}', call_id=f"appel_{self.tour}")
        return ModelResponse(output=[appel], usage=Usage(), response_id=None)

    def stream_response(self, *args, **options):
        raise NotImplementedError


agent = Agent(name="Maire de Lille", model=FauxModele(), tools=[tester_fermeture])
try:
    resultat = Runner.run_sync(agent, "Et si on fermait la rue X ?", max_turns=3,
                               run_config=RunConfig(tracing_disabled=True))
    print("Réponse :", resultat.final_output)
except MaxTurnsExceeded as erreur:
    print("Arrêt sans réponse :", erreur)
