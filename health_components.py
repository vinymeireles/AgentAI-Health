# ==========================================================
# health_components.py
# Agentes e tarefas para o AgentAI Health
# ==========================================================
from crewai import Agent, Task, LLM
from textwrap import dedent
import os

class HealthAgents:
    def __init__(self):
        self.llm = LLM(model="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY"))

    def profile_agent(self):
        return Agent(
            role="Analista de perfil de saúde",
            goal=dedent("""
                Coletar e analisar dados do usuário (idade, peso, altura, histórico, restrições e objetivos)
                para gerar um resumo clínico-nutricional que oriente os outros agentes.
            """),
            backstory=dedent("""
                Sou um especialista em saúde e bem-estar que avalia o perfil físico e hábitos do usuário
                e identifica prioridades e recomendações de melhoria.
            """),
            llm=self.llm,
            verbose=True,
            max_iter=6,
            allow_delegation=False
        )

    def workout_agent(self):
        return Agent(
            role="Personal Trainer Virtual",
            goal="Gerar planos de treino personalizados considerando objetivos, restrições e disponibilidade.",
            backstory=dedent("""
                Sou um treinador que adapta treinos para iniciantes, intermediários e avançados com base
                em metas de força, resistência e composição corporal.
            """),
            llm=self.llm,
            verbose=True,
            max_iter=8,
            allow_delegation=False
        )

    def nutrition_agent(self):
        return Agent(
            role="Nutricionista Virtual",
            goal="Criar plano alimentar saudável, prático e compatível com preferências e restrições alimentares.",
            backstory=dedent("""
                Sou um nutricionista que equilibra calorias, macronutrientes e preferências pessoais de forma sustentável.
            """),
            llm=self.llm,
            verbose=True,
            max_iter=8,
            allow_delegation=False
        )

    def motivation_agent(self):
        return Agent(
            role="Coach Motivacional",
            goal="Gerar mensagens motivacionais e micro-hábitos para melhorar consistência e disciplina.",
            backstory=dedent("""
                Sou um coach que entende comportamento humano e ajuda o usuário a manter hábitos saudáveis
                por meio de incentivo diário e foco em pequenas vitórias.
            """),
            llm=self.llm,
            verbose=True,
            max_iter=4,
            allow_delegation=False
        )


class HealthTasks:
    def profile_task(self, agent, profile_data):
        return Task(
            description=dedent(f"""
                Avaliar o perfil do usuário com base nos dados abaixo e gerar recomendações iniciais.
                
                Dados do Usuário:
                {profile_data}
            """),
            expected_output=dedent("""
                Relatório em markdown contendo:
                - Sumário do perfil (idade, IMC, restrições)
                - Objetivos sugeridos
                - Pontos de atenção e recomendações gerais
            """),
            agent=agent,
            output_file="perfil_saude.md"
        )

    def workout_task(self, context, agent, goals, availability):
        return Task(
            description=dedent(f"""
                Criar um plano de treino semanal baseado no perfil do usuário.
                Considere:
                - Objetivos: {goals}
                - Disponibilidade: {availability}
            """),
            expected_output=dedent("""
                Plano de treino em markdown com:
                - Divisão semanal
                - Exercícios por dia com repetições e tempos
                - Duração estimada por sessão
                - Progressão semanal
            """),
            context=context,
            agent=agent,
            output_file="plano_treino.md"
        )

    def nutrition_task(self, context, agent, goals, preferences):
        return Task(
            description=dedent(f"""
                Elaborar plano alimentar personalizado conforme os objetivos e restrições do usuário.
                
                Objetivos: {goals}
                Preferências Alimentares: {preferences}
            """),
            expected_output=dedent("""
                Plano alimentar em markdown com:
                - Calorias e macronutrientes estimados
                - Refeições por dia (café, almoço, jantar, lanches)
                - Alternativas e dicas
            """),
            context=context,
            agent=agent,
            output_file="plano_nutricional.md"
        )

    def motivation_task(self, context, agent):
        return Task(
            description=dedent("""
                Criar uma lista de mensagens motivacionais e micro-hábitos diários com base no plano do usuário.
            """),
            expected_output=dedent("""
                Checklist motivacional + 30 frases inspiradoras em markdown.
            """),
            context=context,
            agent=agent,
            output_file="motivacao.md"
        )
