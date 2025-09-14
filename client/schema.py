from pydantic import BaseModel


class Tool(BaseModel):
    name: str
    arguments: dict


class GenericResponse(BaseModel):
    text_response: str
    required_tools: list[Tool]
    refusal: str

    def __str__(self):
        return f'\ntext: {self.text_response}\ntools:{self.required_tools}\nrefusal: {self.refusal}\n'
