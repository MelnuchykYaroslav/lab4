from pydantic import BaseModel, Field
class User(BaseModel):
    id: int
    name: str = Field(max_length=10)
def use_pydantic():
    try: return f'Pydantic: Валідація успішна для {User(id=1, name="Admin").name}'
    except Exception as e: return f'Pydantic: Помилка: {e}'