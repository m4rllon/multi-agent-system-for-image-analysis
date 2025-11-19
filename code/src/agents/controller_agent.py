import mesa
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
minha_chave = os.getenv("GOOGLE_API_KEY")
print('CHAVE:', minha_chave)

class GeminiAgent(mesa.Agent):
    def __init__(self, model, user_prompt):
        # Pass the parameters to the parent class.
        super().__init__(model)
        # The client gets the API key from the environment variable `GEMINI_API_KEY`.
        self.user_prompt = user_prompt
        
        self.ai_instructions = """
            Você é um Agente Especialista em Recuperação de Informação Visual.
            Seu objetivo é receber uma busca vaga de um usuário e quebrá-la em 
            3 descrições visuais detalhadas e específicas para um modelo de busca vetorial.
            Retorne apenas a lista de descrições, separadas por quebra de linha e em inglês.
        """

        self.client = genai.Client(api_key=minha_chave)

    def get_ai_response(self):
        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                config=types.GenerateContentConfig(
                    system_instruction=self.ai_instructions),
                contents=self.user_prompt
            )
            return response.text
        except:
            print('Erro ao chamar agente Gemini')

    def step(self):
        print(self.get_ai_response())
        return