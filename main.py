
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Optional

# inicialização da API
app = FastAPI(
    title="The Walking Dead API",
    description="Uma API para gerenciar os personagens da série."
)

# definindo modelo
class Personagem(BaseModel):
    id: Optional[int] = None
    nome: str
    status: str
    descricao: Optional[str] = None

# Modelo para o método PATCH, onde todos os campos são opcionais
class AtualizacaoPersonagem(BaseModel):
    nome: Optional[str] = None
    status: Optional[str] = None
    descricao: Optional[str] = None


# simulando banco de dados
personagens = {
    1: Personagem(id=1, nome="Rick Grimes", status="Desconhecido", descricao="Líder do grupo principal."),
    2: Personagem(id=2, nome="Daryl Dixon", status="Vivo", descricao="Especialista em sobrevivência e rastreamento."),
    3: Personagem(id=3, nome="Michonne", status="Viva", descricao="Habilidosa com uma katana."),
    4: Personagem(id=4, nome="Glenn Rhee", status="Morto", descricao="Conhecido por sua agilidade e otimismo."),
}

# criando endpoints
@app.get("/personagens")
async def get_todos_personagens():
    return personagens

# endpoint pro metodo patch
@app.patch("/personagens/{personagem_id}", response_model=Personagem)
async def patch_personagem(personagem_id: int, personagem_atualizado: AtualizacaoPersonagem):
    # verifica se o personagem existe no banco de dados
    if personagem_id not in personagens:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Personagem com ID {personagem_id} não encontrado."
        )
    personagem_armazenado = personagens[personagem_id]

    # Converte o modelo de atualização para um dicionário
    # excluindo os campos que não foram enviados (valor None)
    dados_atualizacao = personagem_atualizado.model_dump(exclude_unset=True)

    # atualiza cada campo do personagem armazenado com os novos dados
    for campo, valor in dados_atualizacao.items():
        setattr(personagem_armazenado, campo, valor)

    # salva o personagem de volta no banco
    personagens[personagem_id] = personagem_armazenado

    return personagem_armazenado

# comando pra rodar a aplicação (opcional)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)