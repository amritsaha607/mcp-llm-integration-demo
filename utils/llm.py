from openai import OpenAI


class LLM:

    def __init__(self, base_url, system_prompt, api_key=None, read_only=True, default_model: str = ''):
        self.agent = OpenAI(
            base_url=base_url,
            api_key=api_key,
        )
        self.system_prompt = system_prompt
        self.read_only = read_only
        self.default_model = default_model
        self.initialize()

    def initialize(self):
        self.messages = [
            {
                'role': 'system',
                'content': self.system_prompt,
            }
        ]

    def add_message(self, message: dict):
        self.messages.append(message)

    def create_message(self, role, content):
        return {
            'role': role,
            'content': content,
        }

    def get_response(self, messages=None, model_name: str = ''):
        if messages is None:
            messages = self.messages

        if len(model_name) == 0:
            model_name = self.default_model

        completion = self.agent.chat.completions.create(
            model=model_name,
            messages=messages,
        )
        return completion.choices[0].message.content

    def predict(self, prompt):

        user_prompt_message = self.create_message('user', prompt)

        messages = self.messages + [user_prompt_message]
        response = self.get_response(messages)

        if self.read_only is False:
            messages += self.create_message('assistant', response)
            self.messages = messages

        return response
