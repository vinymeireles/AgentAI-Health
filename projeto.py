import streamlit as st


# ======================================
# 🔧 Configurações iniciais
# ======================================
st.set_page_config(page_title="Agentes de IA para Saúde e Bem-Estar", page_icon="🏋️", layout="wide")

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# ======================================
# 🎯 Cabeçalho do Projeto
# ======================================
def render_projeto():

    st.title("🤖 Projeto: Agentes de IA para Saúde e Bem-Estar")
    st.markdown("---")

    st.info("""
    Solução baseada em **IA Multiagente** para automatizar a criação de planos personalizados de **treino e nutrição**,
    oferecendo acompanhamento inteligente e motivacional para usuários que buscam **melhorar saúde, forma física e hábitos**.
    """)

    # ======================================
    # 🧭 Cenário
    # ======================================
    st.header("🧭 Cenário Atual da Saúde e Bem-Estar")
    st.markdown("""
    Vivemos uma era em que o acesso à informação sobre **vida saudável** nunca foi tão amplo — 
    ainda assim, a maioria das pessoas enfrenta **dificuldades em manter constância**, alinhar 
    **alimentação equilibrada**, **rotinas de treino personalizadas** e **hábitos sustentáveis** no longo prazo.

    Profissionais de saúde, academias e personal trainers encontram limitações de **tempo** e **recursos**
    para atender cada pessoa de forma realmente individualizada, o que torna o processo **caro, demorado e pouco escalável**.

    O avanço da **inteligência artificial** abre novas possibilidades de oferecer **suporte personalizado em larga escala**,
    democratizando o acesso a planos de saúde inteligentes, adaptativos e motivacionais.
    """)

    st.markdown("---")

    # ======================================
    # ⚙️ Desafios
    # ======================================
    st.header("⚙️ Desafios Identificados")
    st.markdown("""
    Apesar do crescente interesse por bem-estar, vários obstáculos dificultam a adesão a programas de saúde:

    - 🕒 **Personalização manual** de planos de treino e nutrição é demorada e ineficiente.  
    - 🧩 **Falta de integração** entre rotina, dieta e condicionamento físico.  
    - 🧠 **Ausência de acompanhamento motivacional constante**, levando à desistência.  
    - 📉 **Baixa adesão** a programas por falta de feedback personalizado.  
    - ⚙️ **Necessidade de automação inteligente** para suportar diferentes perfis e objetivos.

    Esses desafios motivaram o desenvolvimento de uma solução com **múltiplos agentes de IA colaborativos**.
    """)

    st.markdown("---")

    # ======================================
    # 🤖 Solução Multiagente
    # ======================================
    st.header("🤖 Solução Proposta — Sistema Multiagente com IA")
    st.markdown("""
    A solução proposta é um **assistente virtual de saúde integrada** que utiliza **vários agentes de IA**
    trabalhando de forma coordenada para gerar **planos de treino e nutrição personalizados**, 
    com acompanhamento contínuo e relatórios automáticos em PDF.

    Cada agente desempenha um papel específico dentro de uma **estrutura cooperativa**, garantindo que as decisões
    sejam contextualizadas, consistentes e ajustadas em tempo real às necessidades do usuário.
    """)

    st.markdown("""
    #### 👥 Agentes de IA e suas Funções
    1. **Analista de Perfil de Saúde**  
    Avalia idade, peso, altura, histórico médico e objetivos pessoais.  
    Cria uma base de dados individual que orienta os demais agentes.

    2. **Personal Trainer Virtual**  
    Gera planos de treino detalhados, considerando tempo disponível, nível de condicionamento e metas.  
    Adapta automaticamente o plano conforme o progresso e feedback do usuário.

    3. **Nutricionista Virtual**  
    Elabora planos alimentares equilibrados e personalizados, ajustando calorias, macros e preferências alimentares.  
    Sugere substituições e melhorias contínuas na dieta.

    4. **Coach Motivacional**  
    Fornece mensagens inspiradoras, metas diárias e recomendações de micro-hábitos.  
    Atua como apoio emocional e psicológico para manter a constância no processo.
    """)

    st.markdown("---")

    # ======================================
    # 🎯 Objetivos
    # ======================================
    st.header("🎯 Objetivos do Projeto")
    st.markdown("""
    O projeto **AgentAI Health** busca unir o poder da **IA colaborativa** com o conhecimento de especialistas humanos
    para transformar a maneira como cuidamos da nossa saúde.

    Principais objetivos:
    - 🤖 **Automatizar** a criação de planos personalizados de treino e nutrição.  
    - 💪 **Aumentar o engajamento** e a adesão a rotinas saudáveis.  
    - 🧠 **Gerar recomendações inteligentes** com base em dados e comportamento do usuário.  
    - 🩺 **Facilitar o acompanhamento contínuo**, integrando análise de progresso e relatórios automáticos.  
    - 🧩 **Construir uma base modular e escalável**, utilizando o framework **CrewAI** como orquestrador de agentes.

    Essa abordagem oferece uma solução **humanizada, inteligente e acessível**, capaz de atender diferentes perfis com eficiência.
    """)

    st.markdown("---")

    # ======================================
    # 💡 Tecnologia e Metodologia
    # ======================================
    st.header("💡 Tecnologia e Metodologia")
    st.markdown("""
    O projeto utiliza uma arquitetura **multiagente**, fundamentada na colaboração entre componentes autônomos de IA.
    Cada agente é responsável por uma função específica e se comunica com os demais, criando uma rede inteligente de decisões.

    **Principais tecnologias e conceitos aplicados:**
    - 🧠 **CrewAI Framework** — Orquestra e coordena as ações entre agentes especializados.  
    - 🔄 **Abordagem ReAct (Reasoning + Action)** — Permite que os agentes **pensem, ajam e aprendam** com base em observações.  
    - 🧩 **Troca de contexto entre agentes** — Informações de treino, nutrição e motivação são compartilhadas dinamicamente.  
    - 🧾 **Geração automática de PDFs** — Utiliza **ReportLab** e **Markdown2** para criar relatórios profissionais.

    #### 📊 Ciclo ReAct em ação:
    1. **Thought (Pensamento):** o agente analisa dados e contexto do usuário.  
    2. **Action (Ação):** realiza cálculos, gera recomendações ou executa tarefas.  
    3. **Observation (Observação):** avalia os resultados e ajusta sua estratégia.  
    4. 🔁 **Repetição contínua:** o ciclo se repete até atingir a melhor resposta possível.
    """)

    st.markdown("---")

    # ======================================
    # 🚀 Resultados Esperados
    # ======================================
    st.header("🚀 Resultados Esperados")
    st.markdown("""
    Com o **AgentAI Health**, espera-se alcançar resultados significativos tanto para usuários quanto para profissionais:

    - ⚡ **Geração instantânea** de planos completos de treino e nutrição.  
    - 🧱 **Expansão modular** — novos agentes podem ser adicionados facilmente (ex: sono, hidratação, saúde mental).  
    - 💬 **Acompanhamento motivacional contínuo**, com mensagens e alertas personalizados.  
    - 💰 **Redução de custos e tempo** de atendimento em academias e consultórios.  
    - 🌍 **Acesso democrático** a recomendações de qualidade, com suporte 24/7 baseado em IA.

    Essa automação amplia o alcance do conhecimento humano, tornando a saúde preventiva mais acessível e eficaz.
    """)

    st.markdown("---")

    # ======================================
    # 🗂️ Conclusão
    # ======================================
    st.header("🗂️ Conclusão")
    st.success("""
    O projeto **AgentAI Health** demonstra como os **sistemas multiagentes de IA** podem revolucionar a forma
    como acompanhamos saúde e bem-estar.  

    Ao integrar **treino físico**, **nutrição personalizada** e **suporte motivacional**, 
    cria-se uma experiência unificada, adaptativa e escalável — um verdadeiro **ecossistema inteligente de autocuidado**.

    Essa convergência entre **tecnologia e ciência da saúde** abre caminho para uma nova era de acompanhamento personalizado,
    com foco em **autonomia, constância e qualidade de vida**.
    """)
