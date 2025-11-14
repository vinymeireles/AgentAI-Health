# ==========================================================
# 🤖 AgentAI Health - Personal Trainer e Nutricionista Virtual
# ==========================================================
# login padrão: admin | senha: admin123
# ==========================================================

import streamlit as st
import sqlite3
import os, time
import hashlib
import binascii
import hmac
from datetime import datetime
from crewai import Crew, Process
from health_components import HealthAgents, HealthTasks
from health_utils import load_markdown, save_markdown, convert_md_to_pdf, file_exists
from health_tools import calcular_imc, classificar_imc
import shutil

# Navegação por menu
from streamlit_option_menu import option_menu

# Importa renderizadores de página
from projeto import render_projeto
from sobre import render_sobre

# ==========================================================
# CONFIGURAÇÕES INICIAIS
# ==========================================================
DB_PATH = "users_health.db"
OUTPUT_DIR = os.path.join(os.getcwd(), "saude")
os.makedirs(OUTPUT_DIR, exist_ok=True)

st.set_page_config(page_title="AgentAI Health", page_icon="🏋️", layout="wide")

# Style: CSS para esconder o menu hamburger (☰) e o footer
if os.path.exists('style.css'):
    with open('style.css') as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ==========================================================
# BANCO DE DADOS / LOGIN
# (mantive todas as funções originais)
# ==========================================================
def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user',
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()

    cur.execute("SELECT id FROM users WHERE username='admin'")
    if not cur.fetchone():
        pwd_hash, salt = hash_password('admin123')
        cur.execute(
            "INSERT INTO users (username, password_hash, salt, role, created_at) VALUES (?, ?, ?, ?, ?)",
            ('admin', pwd_hash, salt, 'admin', datetime.utcnow().isoformat())
        )
        conn.commit()
    conn.close()

def hash_password(password: str, salt: bytes = None):
    if salt is None:
        salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 200000)
    return binascii.hexlify(dk).decode(), binascii.hexlify(salt).decode()

def verify_password(stored_hash_hex, stored_salt_hex, password_attempt):
    salt = binascii.unhexlify(stored_salt_hex)
    attempt_hash_hex, _ = hash_password(password_attempt, salt)
    return hmac.compare_digest(attempt_hash_hex, stored_hash_hex)

def authenticate_user(username, password):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT password_hash, salt, role FROM users WHERE username=?", (username,))
    row = cur.fetchone()
    conn.close()
    if not row:
        return False, "Usuário não encontrado", None
    stored_hash, stored_salt, role = row
    ok = verify_password(stored_hash, stored_salt, password)
    return (True, "Autenticado", role) if ok else (False, "Senha incorreta", None)

init_db()

# ==========================================================
# CONTROLE DE SESSÃO
# ==========================================================
if 'authenticated' not in st.session_state:
    st.session_state['authenticated'] = False
if 'login_flag' not in st.session_state:
    st.session_state['login_flag'] = False

# ==========================================================
# TELA DE LOGIN
# ==========================================================
if not st.session_state['authenticated']:
  
    st.title("🔐 Acesso - AgentAI Health")
    
    # Formulário de login
    with st.container(border=True):
        username = st.text_input("Usuário")
        password = st.text_input("Senha", type="password")
        submitted = st.button("Entrar")

        if submitted or st.session_state['login_flag']:
            if not st.session_state['login_flag']:
                with st.spinner("🔄 Verificando credenciais, aguarde..."):
                    ok, msg, role = authenticate_user(username.strip(), password)
                    time.sleep(1.2)  # pequena pausa visual (~1 segundo)
                    if ok:
                        st.session_state['authenticated'] = True
                        st.session_state['username'] = username
                        st.session_state['role'] = role
                        st.session_state['login_flag'] = True
                        st.rerun()
                    else:
                        st.error(msg)
            else:
                st.session_state['login_flag'] = False
    st.stop()

# ==========================================================
# ÁREA PRINCIPAL (header + menu)
# ==========================================================
st.sidebar.image("Img/logoAI.png", width=150)
st.sidebar.markdown("")
st.sidebar.markdown(f"👋 Olá, **{st.session_state.username}**!")
st.sidebar.markdown("")
if st.sidebar.button("🚪 Sair"):
    for key in ["authenticated", "username", "role", "login_flag"]:
        st.session_state[key] = False if key == "authenticated" else ""
    st.rerun()

# ==========================================================
# Função: limpa todos os outputs (arquivos) do OUTPUT_DIR
# ==========================================================
def clear_output_dir():
    try:
        for file in os.listdir(OUTPUT_DIR):
            path = os.path.join(OUTPUT_DIR, file)
            # evite remover arquivos inesperados: aceite somente md/pdf/zip
            if os.path.isfile(path) and file.lower().endswith(('.md', '.pdf', '.zip')):
                os.remove(path)
        return True
    except Exception as e:
        st.error(f"Erro ao limpar OUTPUT_DIR: {e}")
        return False

# ==========================================================
# Barra de navegação
# ==========================================================
selected = option_menu(
    menu_title=None,
    options=["Aplicativo", "Projeto", "Sobre"],
    icons=["robot", "book", "info-circle"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": "#007BFF", "border-radius": "8px", "margin-bottom": "18px"},
        "icon": {"color": "white", "font-size": "18px"},
        "nav-link": {"color": "white", "font-size": "15px", "padding": "8px 18px"},
        "nav-link-selected": {"background-color": "#0056b3", "font-weight": "bold", "color": "white"},
    },
)

# Estrutura esperada MD -> PDF


# ==========================================================
# ROTEAMENTO INTERNO
# ==========================================================
if selected == "Projeto":
    render_projeto()
    gerar = False
elif selected == "Sobre":
    render_sobre()
    gerar = False
else:
    # Página principal — formulário etc.
    st.title("🤖 AgentAI Health")
    st.markdown("### 🏋️ Personal Trainer + 🍎 Nutricionista Virtual")
    st.markdown("Preencha seus dados de saúde e receba planos de treino e alimentação personalizados.")

    # Perfis e form...
    st.markdown("### 👤 Perfis Rápidos (exemplos)")
    perfis = {
        "🏃‍♀️ Emagrecimento Saudável": {
            "idade": 34, "peso": 78, "altura": 170, "sexo": "Feminino",
            "condicoes": "Nenhuma restrição médica.",
            "objetivos": "Reduzir gordura corporal e aumentar disposição.",
            "disponibilidade": "4x por semana, 40 minutos por treino.",
            "preferencias": "Dieta equilibrada com proteínas magras e frutas."
        },
        "💪 Ganho de Massa Magra": {
        "idade": 27, "peso": 68, "altura": 180, "sexo": "Masculino",
        "condicoes": "Metabolismo acelerado.",
        "objetivos": "Ganhar massa muscular e força funcional.",
        "disponibilidade": "5x por semana, 1 hora por treino.",
        "preferencias": "Alta ingestão de proteínas e carboidratos complexos."
    },
    "🩺 Controle de Saúde": {
        "idade": 52, "peso": 82, "altura": 162, "sexo": "Feminino",
        "condicoes": "Hipertensão controlada.",
        "objetivos": "Melhorar resistência e reduzir gordura corporal.",
        "disponibilidade": "3x por semana, 45 minutos.",
        "preferencias": "Alimentação leve, pouco sal e rica em gorduras boas."
    },
    "🧘‍♀️ Equilíbrio e Energia": {
        "idade": 38, "peso": 64, "altura": 168, "sexo": "Feminino",
        "condicoes": "Nenhuma restrição médica.",
        "objetivos": "Aumentar energia e reduzir estresse.",
        "disponibilidade": "4x por semana, yoga e treino funcional.",
        "preferencias": "Dieta vegetariana com alimentos naturais."
    },
    "🏃‍♂️ Performance Esportiva": {
        "idade": 30, "peso": 74, "altura": 176, "sexo": "Masculino",
        "condicoes": "Nenhuma restrição médica.",
        "objetivos": "Melhorar performance para corrida de 10 km.",
        "disponibilidade": "5x por semana, alternando cardio e força.",
        "preferencias": "Dieta rica em carboidratos complexos e proteínas magras."
    }
        
}

    perfil_escolhido = st.selectbox("Selecione um perfil de exemplo (preenche o formulário abaixo):", ["Nenhum"] + list(perfis.keys()))
    if perfil_escolhido != "Nenhum":
        perfil = perfis[perfil_escolhido]
        st.success(f"✅ Perfil '{perfil_escolhido}' carregado — verifique/edite os campos abaixo.")
        for k, v in perfil.items():
            st.session_state[k] = v
    else:
        for campo in ["idade", "peso", "altura", "sexo", "condicoes", "objetivos", "disponibilidade", "preferencias"]:
            st.session_state[campo] = st.session_state.get(campo, "")

    gerar = False
    limpar = False

    with st.form("form_saude"):
        st.subheader("📋 Perfil do Usuário")

        try:
            idade_default = int(st.session_state.get("idade", 30))
        except (TypeError, ValueError):
            idade_default = 30

        try:
            peso_default = float(st.session_state.get("peso", 75.0))
        except (TypeError, ValueError):
            peso_default = 75.0

        try:
            altura_default = float(st.session_state.get("altura", 175.0))
        except (TypeError, ValueError):
            altura_default = 175.0

        col1, col2, col3 = st.columns(3)
        with col1:
            idade = st.number_input("Idade", min_value=10, max_value=120, value=idade_default)
        with col2:
            peso = st.number_input("Peso (kg)", min_value=20.0, max_value=300.0, value=peso_default)
        with col3:
            altura = st.number_input("Altura (cm)", min_value=100.0, max_value=230.0, value=altura_default)

        imc = calcular_imc(peso, altura)
        st.info(f"💡 Seu IMC é **{imc}** → {classificar_imc(imc)}")

        sexo = st.selectbox(
            "Sexo",
            ["Masculino", "Feminino", "Outro"],
            index=0 if st.session_state.get("sexo", "Masculino") == "Masculino" else 1
        )
        condicoes = st.text_area("Condições médicas / restrições", st.session_state.get("condicoes", ""))
        objetivos = st.text_area("Objetivos (ex: perder peso, ganhar massa, melhorar resistência)", st.session_state.get("objetivos", ""))
        disponibilidade = st.text_input("Disponibilidade (ex: 3x por semana, 45min por sessão)", st.session_state.get("disponibilidade", ""))
        preferencias = st.text_area("Preferências alimentares (ex: vegetariano, sem lactose)", st.session_state.get("preferencias", ""))

        colA, colB = st.columns(2)
        with colA:
            gerar = st.form_submit_button("🚀 Gerar Planos")
        with colB:
            limpar = st.form_submit_button("🧹 Limpar")

   # --- tratamento do botão limpar (fora do with, imediatamente após o form) ---
    if limpar:
        # 1) limpa arquivos do OUTPUT_DIR
        ok_files = clear_output_dir()

        # 2) redefine explicitamente os valores dos campos do formulário no session_state
        # (use valores padrão consistentes com seus number_inputs / selectbox)
        st.session_state['idade'] = 30
        st.session_state['peso'] = 75.0
        st.session_state['altura'] = 175.0
        st.session_state['sexo'] = "Masculino"
        st.session_state['condicoes'] = ""
        st.session_state['objetivos'] = ""
        st.session_state['disponibilidade'] = ""
        st.session_state['preferencias'] = ""

        # Se você tiver outros campos que popula via perfis, zere-os também:
        for k in list(st.session_state.keys()):
            if k.startswith("perfil_"):  # exemplo, ajuste conforme seu app
                st.session_state[k] = ""

        # 3) feedback ao usuário
        if ok_files:
            st.success("🧼 Dados e relatórios limpos! Formulário redefinido aos padrões.")
        else:
            st.warning("⚠️ Erro ao limpar arquivos — mas os campos do formulário foram redefinidos.")

        # 4) força rerun para que widgets usem os novos valores do session_state
        st.rerun()

    gerar = gerar if "gerar" in locals() else False

# ==========================================================
# EXECUÇÃO DOS AGENTES
# ==========================================================
# Estrutura de arquivos esperados (MD -> PDF)
    expected_files = {
        "perfil_saude.md": "perfil_saude.pdf",
        "plano_treino.md": "plano_treino.pdf",
        "plano_nutricional.md": "plano_nutricional.pdf",
        "motivacao.md": "motivacao.pdf"
    }
    
    if gerar:
        with st.spinner("🤖 Gerando relatórios... aguarde alguns instantes"):
            agents = HealthAgents()
            tasks = HealthTasks()

            profile_agent = agents.profile_agent()
            workout_agent = agents.workout_agent()
            nutrition_agent = agents.nutrition_agent()
            motivation_agent = agents.motivation_agent()

            profile_data = {
                "idade": idade, "peso": peso, "altura": altura, "sexo": sexo,
                "condicoes": condicoes, "objetivos": objetivos,
                "disponibilidade": disponibilidade, "preferencias": preferencias
            }

            profile_task = tasks.profile_task(profile_agent, profile_data)
            workout_task = tasks.workout_task([profile_task], workout_agent, objetivos, disponibilidade)
            nutrition_task = tasks.nutrition_task([profile_task], nutrition_agent, objetivos, preferencias)
            motivation_task = tasks.motivation_task([workout_task, nutrition_task], motivation_agent)

            crew = Crew(
                agents=[profile_agent, workout_agent, nutrition_agent, motivation_agent],
                tasks=[profile_task, workout_task, nutrition_task, motivation_task],
                process=Process.sequential,
                full_output=True,
                verbose=True
            )

            try:
                result = crew.kickoff()
            except Exception as e:
                st.error(f"Erro ao executar agentes: {e}")
                result = None

        # mover MD gerados para OUTPUT_DIR
        moved_any = False
        for md_name, pdf_name in expected_files.items():
            src_cwd = os.path.join(os.getcwd(), md_name)
            dest_md = os.path.join(OUTPUT_DIR, md_name)
            if os.path.exists(src_cwd):
                try:
                    shutil.move(src_cwd, dest_md)
                    moved_any = True
                except Exception as e:
                    st.warning(f"Não foi possível mover {md_name} para {OUTPUT_DIR}: {e}")
            elif os.path.exists(dest_md):
                moved_any = True

        # converter MD -> PDF somente quando MD existir em OUTPUT_DIR
        for md_name, pdf_name in expected_files.items():
            md_path = os.path.join(OUTPUT_DIR, md_name)
            pdf_path = os.path.join(OUTPUT_DIR, pdf_name)
            if os.path.exists(md_path):
                ok = convert_md_to_pdf(md_path, pdf_path)
                if not ok:
                    st.warning(f"Falha ao converter {md_name} para PDF.")
            else:
                st.info(f"Atenção: {md_name} não foi gerado pelos agentes.")

        st.success("✅ Planos e relatórios processados (movidos/convertidos).")


# ==========================================================
# EXIBIÇÃO E DOWNLOADS (somente na página "Aplicativo")
# ==========================================================
if selected == "Aplicativo":
    if any(os.path.exists(os.path.join(OUTPUT_DIR, md)) for md in expected_files.keys()):
        tabs = st.tabs(["🩺 Perfil", "🏋️ Treino", "🍽️ Nutrição", "💬 Motivação", "📥 Downloads"])

        with tabs[0]:
            md_path = os.path.join(OUTPUT_DIR, "perfil_saude.md")
            content = load_markdown(md_path) if os.path.exists(md_path) else None
            if content:
                st.markdown(content)
            else:
                st.info("Nenhum perfil gerado ainda.")

        with tabs[1]:
            md_path = os.path.join(OUTPUT_DIR, "plano_treino.md")
            content = load_markdown(md_path) if os.path.exists(md_path) else None
            if content:
                st.markdown(content)
            else:
                st.info("Nenhum plano de treino gerado ainda.")

        with tabs[2]:
            md_path = os.path.join(OUTPUT_DIR, "plano_nutricional.md")
            content = load_markdown(md_path) if os.path.exists(md_path) else None
            if content:
                st.markdown(content)
            else:
                st.info("Nenhum plano nutricional gerado ainda.")

        with tabs[3]:
            md_path = os.path.join(OUTPUT_DIR, "motivacao.md")
            content = load_markdown(md_path) if os.path.exists(md_path) else None
            if content:
                st.markdown(content)
            else:
                st.info("Nenhuma mensagem de motivação gerada ainda.")

        with tabs[4]:
            st.subheader("📥 Relatórios em PDF disponíveis para download")

            # Lista de PDFs disponíveis
            pdfs = [f for f in os.listdir(OUTPUT_DIR) if f.lower().endswith(".pdf")]

            if pdfs:
                for file in pdfs:
                    path = os.path.join(OUTPUT_DIR, file)
                    if os.path.exists(path):
                        # Lê os bytes uma única vez e mantém em memória
                        with open(path, "rb") as f:
                            pdf_bytes = f.read()

                        # Cada botão de download é independente — sem rerun após clique
                        st.download_button(
                            label=f"📄 Baixar {file}",
                            data=pdf_bytes,
                            file_name=file,
                            mime="application/pdf",
                            use_container_width=False
                        )
                    else:
                        st.warning(f"⚠️ Arquivo esperado não encontrado: {file}")
            else:
                st.info("Nenhum PDF disponível para download ainda.")

                    
    else:
        st.info("Nenhum relatório disponível ainda. Gere planos usando o formulário acima.")

st.info("🧠 Desenvolvido por Vinicius Meireles | AgentAI Health 2025")
