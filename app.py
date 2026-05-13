
import random
import base64
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Show da Dação",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

AUDIO_FILE = "perguntashowdomilhao_1.mp3"

def tocar_audio():
    """Toca o áudio quando houver interação do usuário."""
    audio_path = Path(AUDIO_FILE)
    if audio_path.exists():
        audio_bytes = audio_path.read_bytes()
        audio_base64 = base64.b64encode(audio_bytes).decode()
        st.markdown(
            f"""
            <audio autoplay>
                <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
            </audio>
            """,
            unsafe_allow_html=True
        )

BANCO_PERGUNTAS = [
    {
        "pergunta": "Na dação em pagamento, o que acontece com a obrigação original quando o credor aceita receber prestação diversa?",
        "opcoes": ["Ela é extinta pela prestação diversa aceita", "Ela é automaticamente anulada por vício", "Ela vira sempre uma novação", "Ela continua existindo integralmente"],
        "resposta": "Ela é extinta pela prestação diversa aceita",
        "explicacao": "Na dação em pagamento, o credor aceita receber algo diferente do originalmente devido, extinguindo a obrigação."
    },
    {
        "pergunta": "Qual é o requisito essencial para que exista dação em pagamento?",
        "opcoes": ["Aceitação do credor", "Autorização judicial obrigatória", "Pagamento apenas em dinheiro", "Registro em cartório em todos os casos"],
        "resposta": "Aceitação do credor",
        "explicacao": "Sem aceitação do credor, o devedor não pode impor prestação diferente da combinada."
    },
    {
        "pergunta": "O artigo 313 do Código Civil estabelece que o credor:",
        "opcoes": ["Não pode ser obrigado a receber prestação diversa da que lhe é devida", "Sempre deve aceitar bem mais valioso", "Pode ser obrigado a receber qualquer prestação", "Deve aceitar pagamento em serviço"],
        "resposta": "Não pode ser obrigado a receber prestação diversa da que lhe é devida",
        "explicacao": "O art. 313 protege a identidade da prestação: o credor não é obrigado a receber algo diferente."
    },
    {
        "pergunta": "João devia R$ 20.000,00 e entregou um carro ao credor, que aceitou como quitação. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Pagamento indevido", "Confusão", "Compensação obrigatória"],
        "resposta": "Dação em pagamento",
        "explicacao": "Houve dação porque uma coisa foi aceita no lugar do dinheiro devido."
    },
    {
        "pergunta": "Na modalidade rem pro pecunia, ocorre:",
        "opcoes": ["Entrega de coisa no lugar de dinheiro", "Entrega de dinheiro no lugar de coisa", "Troca de um serviço por outro serviço", "Pagamento feito por terceiro sem autorização"],
        "resposta": "Entrega de coisa no lugar de dinheiro",
        "explicacao": "Rem pro pecunia significa coisa no lugar de dinheiro."
    },
    {
        "pergunta": "Na modalidade pecunia pro re, ocorre:",
        "opcoes": ["Entrega de dinheiro no lugar de coisa", "Entrega de coisa no lugar de dinheiro", "Substituição do credor", "Extinção sem pagamento"],
        "resposta": "Entrega de dinheiro no lugar de coisa",
        "explicacao": "Pecunia pro re significa dinheiro no lugar da coisa originalmente devida."
    },
    {
        "pergunta": "Na modalidade rem pro re, ocorre:",
        "opcoes": ["Coisa por coisa", "Dinheiro por coisa", "Serviço por dinheiro", "Erro no pagamento"],
        "resposta": "Coisa por coisa",
        "explicacao": "Rem pro re é a substituição de uma coisa por outra coisa."
    },
    {
        "pergunta": "Na modalidade factum pro re, ocorre:",
        "opcoes": ["Serviço ou fato no lugar de coisa", "Coisa no lugar de dinheiro", "Dinheiro no lugar de título", "Pagamento sem dívida"],
        "resposta": "Serviço ou fato no lugar de coisa",
        "explicacao": "Factum pro re ocorre quando um fato ou serviço é aceito no lugar de uma coisa."
    },
    {
        "pergunta": "Se as partes atribuem valor específico à coisa dada em pagamento, qual regra pode incidir segundo o Código Civil?",
        "opcoes": ["Regras da compra e venda", "Regras do comodato", "Regras da doação pura", "Regras da tutela"],
        "resposta": "Regras da compra e venda",
        "explicacao": "Pelo art. 357, se for determinada a estimativa da coisa dada em pagamento, aplicam-se as regras da compra e venda."
    },
    {
        "pergunta": "A entrega de título de crédito em dação em pagamento é tratada, em regra, como:",
        "opcoes": ["Cessão de crédito", "Locação", "Doação", "Comodato"],
        "resposta": "Cessão de crédito",
        "explicacao": "Pelo art. 358, sendo título de crédito a coisa dada em pagamento, a transferência importa cessão."
    },
    {
        "pergunta": "O que é evicção no contexto da dação em pagamento?",
        "opcoes": ["Perda da coisa recebida por causa jurídica anterior", "Atraso no pagamento", "Desistência verbal do devedor", "Perdão automático da dívida"],
        "resposta": "Perda da coisa recebida por causa jurídica anterior",
        "explicacao": "A evicção ocorre quando o credor perde a coisa recebida por causa jurídica anterior à dação."
    },
    {
        "pergunta": "Se o credor perde por evicção a coisa recebida em dação, o que acontece com a obrigação original?",
        "opcoes": ["A obrigação primitiva pode ser restaurada", "A dívida desaparece para sempre", "Surge pagamento indevido automaticamente", "O credor perde qualquer direito"],
        "resposta": "A obrigação primitiva pode ser restaurada",
        "explicacao": "Pelo art. 359, se o credor for evicto da coisa recebida, restaura-se a obrigação primitiva."
    },
    {
        "pergunta": "O devedor tenta entregar um celular no lugar de R$ 3.000,00, mas o credor recusa. Houve dação em pagamento?",
        "opcoes": ["Não, porque faltou aceitação do credor", "Sim, porque o devedor ofereceu outro bem", "Sim, porque celular tem valor econômico", "Sim, automaticamente"],
        "resposta": "Não, porque faltou aceitação do credor",
        "explicacao": "A dação depende da aceitação do credor. Sem ela, a prestação diversa não extingue a dívida."
    },
    {
        "pergunta": "A dação em pagamento se diferencia da novação porque:",
        "opcoes": ["Na dação há entrega de prestação diversa aceita; na novação nasce nova obrigação", "Na dação sempre há erro; na novação sempre há pagamento duplicado", "Na dação não existe credor", "Na dação a dívida nunca se extingue"],
        "resposta": "Na dação há entrega de prestação diversa aceita; na novação nasce nova obrigação",
        "explicacao": "Na dação, extingue-se a obrigação pela prestação diversa aceita. Na novação, a obrigação antiga é substituída por outra."
    },
    {
        "pergunta": "A dação em pagamento exige que a prestação substituta seja sempre mais valiosa que a original?",
        "opcoes": ["Não, basta que o credor aceite", "Sim, obrigatoriamente", "Sim, se for bem móvel", "Sim, se houver título de crédito"],
        "resposta": "Não, basta que o credor aceite",
        "explicacao": "O ponto essencial é a aceitação do credor, não o fato de a prestação ser mais valiosa."
    },
    {
        "pergunta": "Uma empresa deve R$ 100.000,00 e entrega uma sala comercial ao banco, que aceita a quitação. Isso é exemplo de:",
        "opcoes": ["Rem pro pecunia", "Pecunia pro re", "Pagamento indevido", "Mora do credor"],
        "resposta": "Rem pro pecunia",
        "explicacao": "A empresa entregou uma coisa no lugar de dinheiro."
    },
    {
        "pergunta": "Um produtor deveria entregar 500 sacas de soja, mas paga o valor correspondente em dinheiro com aceitação do credor. Isso é exemplo de:",
        "opcoes": ["Pecunia pro re", "Rem pro pecunia", "Rem pro re", "Evicção"],
        "resposta": "Pecunia pro re",
        "explicacao": "O dinheiro foi aceito no lugar da coisa originalmente devida."
    },
    {
        "pergunta": "Um marceneiro devia entregar um móvel, mas o credor aceita a reforma do escritório como quitação. Isso é exemplo de:",
        "opcoes": ["Factum pro re", "Rem pro pecunia", "Pagamento indevido", "Cessão de crédito"],
        "resposta": "Factum pro re",
        "explicacao": "Um serviço foi aceito no lugar da coisa originalmente devida."
    },
    {
        "pergunta": "Se o objeto entregue em dação era roubado e o credor o perde depois, qual é o principal risco jurídico?",
        "opcoes": ["A dívida original pode voltar", "O credor perde tudo e nada pode reclamar", "A dação vira doação", "A obrigação vira pagamento indevido"],
        "resposta": "A dívida original pode voltar",
        "explicacao": "Em caso de evicção, a quitação pode perder efeito e a obrigação primitiva pode ser restaurada."
    },
    {
        "pergunta": "Qual alternativa melhor resume a dação em pagamento?",
        "opcoes": ["Extinção da obrigação por prestação diversa aceita pelo credor", "Criação obrigatória de nova dívida", "Pagamento feito por erro", "Perdão gratuito da dívida"],
        "resposta": "Extinção da obrigação por prestação diversa aceita pelo credor",
        "explicacao": "A essência da dação é extinguir a obrigação mediante entrega de algo diferente, com concordância do credor."
    },
    {
        "pergunta": "O credor aceita receber um terreno em vez do valor em dinheiro devido. A quitação é dada. Qual é o instituto?",
        "opcoes": ["Dação em pagamento", "Pagamento indevido", "Confusão patrimonial", "Mora automática"],
        "resposta": "Dação em pagamento",
        "explicacao": "O credor aceitou coisa diversa do dinheiro devido."
    },
    {
        "pergunta": "A dação em pagamento pode envolver serviço no lugar de coisa?",
        "opcoes": ["Sim, se o credor aceitar", "Não, nunca", "Somente com autorização judicial", "Somente em contrato de trabalho"],
        "resposta": "Sim, se o credor aceitar",
        "explicacao": "A dação pode envolver prestação diversa, inclusive serviço, desde que aceita pelo credor."
    },
    {
        "pergunta": "Qual artigo do Código Civil trata da regra de que o credor não é obrigado a receber prestação diversa?",
        "opcoes": ["Art. 313", "Art. 1º", "Art. 927", "Art. 186"],
        "resposta": "Art. 313",
        "explicacao": "O art. 313 estabelece a regra da identidade da prestação."
    },
    {
        "pergunta": "Qual artigo do Código Civil trata da evicção da coisa recebida em pagamento?",
        "opcoes": ["Art. 359", "Art. 313", "Art. 186", "Art. 927"],
        "resposta": "Art. 359",
        "explicacao": "O art. 359 prevê que, se o credor for evicto da coisa recebida em pagamento, restaura-se a obrigação primitiva."
    },
    {
        "pergunta": "Qual artigo do Código Civil trata da coisa dada em pagamento com valor estimado pelas partes?",
        "opcoes": ["Art. 357", "Art. 313", "Art. 358", "Art. 884"],
        "resposta": "Art. 357",
        "explicacao": "O art. 357 prevê a aplicação das regras da compra e venda quando determinado o preço da coisa dada em pagamento."
    },
    {
        "pergunta": "Qual artigo do Código Civil trata da dação envolvendo título de crédito?",
        "opcoes": ["Art. 358", "Art. 313", "Art. 359", "Art. 927"],
        "resposta": "Art. 358",
        "explicacao": "O art. 358 trata da transferência de título de crédito em pagamento."
    },
    {
        "pergunta": "O devedor pode obrigar o credor a aceitar uma prestação diferente porque ela é mais valiosa?",
        "opcoes": ["Não", "Sim", "Sim, se for imóvel", "Sim, se for dinheiro"],
        "resposta": "Não",
        "explicacao": "Mesmo que a prestação diversa seja mais valiosa, o credor não é obrigado a aceitá-la."
    },
    {
        "pergunta": "Na dação em pagamento, o consentimento do credor serve para:",
        "opcoes": ["Autorizar a substituição da prestação devida", "Criar sempre uma nova obrigação", "Anular automaticamente o contrato", "Transformar qualquer dívida em doação"],
        "resposta": "Autorizar a substituição da prestação devida",
        "explicacao": "O consentimento do credor permite que algo diferente seja recebido para extinguir a obrigação."
    },
    {
        "pergunta": "Se o credor aceita parcialmente um bem em substituição à dívida total, a dação pode ser:",
        "opcoes": ["Parcial, se assim for ajustado", "Sempre nula", "Sempre pagamento indevido", "Sempre novação"],
        "resposta": "Parcial, se assim for ajustado",
        "explicacao": "As partes podem convencionar dação total ou parcial, conforme a extensão da quitação."
    },
    {
        "pergunta": "A dação em pagamento é uma forma de:",
        "opcoes": ["Extinção das obrigações", "Criação de pessoa jurídica", "Responsabilidade penal", "Processo cautelar"],
        "resposta": "Extinção das obrigações",
        "explicacao": "A dação em pagamento é um meio de extinguir obrigação mediante prestação diversa aceita."
    },
]

PREMIOS = ["R$ 1 MIL", "R$ 5 MIL", "R$ 10 MIL", "R$ 25 MIL", "R$ 50 MIL", "R$ 100 MIL", "R$ 250 MIL", "R$ 500 MIL", "R$ 750 MIL", "R$ 1 MILHÃO"]

st.markdown("""
<style>
    .stApp {
        background: radial-gradient(circle at top left, #25348a 0%, #11194f 35%, #080d2e 100%);
        color: white;
    }

    header[data-testid="stHeader"] { background: transparent; }

    .main-title {
        text-align: center;
        font-size: 52px;
        font-weight: 900;
        color: #ffdd33;
        text-shadow: 3px 3px 0px #8b0000;
        margin-bottom: 0px;
    }

    .subtitle {
        text-align: center;
        font-size: 20px;
        color: #ffffff;
        margin-bottom: 25px;
    }

    .question-box {
        background: linear-gradient(180deg, #b00000, #720000);
        border: 3px solid white;
        border-radius: 18px;
        padding: 28px;
        color: white;
        font-size: 28px;
        font-weight: 800;
        box-shadow: 0 0 18px rgba(255,255,255,0.25);
        margin-bottom: 18px;
    }

    .score-box {
        background: linear-gradient(180deg, #111827, #020617);
        border: 2px solid #ffdd33;
        border-radius: 18px;
        padding: 18px;
        text-align: center;
        color: white;
        box-shadow: 0 0 14px rgba(255,221,51,0.25);
    }

    .score-number {
        font-size: 45px;
        font-weight: 900;
        color: #ffdd33;
    }

    .small-label {
        font-size: 15px;
        color: #d1d5db;
    }

    .result-good {
        background: #064e3b;
        border: 3px solid #22c55e;
        border-radius: 18px;
        padding: 22px;
        color: white;
        font-size: 25px;
        font-weight: 900;
        text-align: center;
    }

    .result-bad {
        background: #7f1d1d;
        border: 3px solid #ef4444;
        border-radius: 18px;
        padding: 22px;
        color: white;
        font-size: 25px;
        font-weight: 900;
        text-align: center;
    }

    .final-box {
        background: linear-gradient(180deg, #facc15, #f97316);
        color: #111827;
        border-radius: 22px;
        padding: 30px;
        text-align: center;
        border: 4px solid white;
        box-shadow: 0 0 25px rgba(250,204,21,0.45);
    }

    .final-title {
        font-size: 42px;
        font-weight: 900;
    }

    .final-score {
        font-size: 64px;
        font-weight: 900;
    }

    /* ======= ALTERNATIVAS CLARAS ======= */

    div[data-testid="stRadio"] {
        background: transparent !important;
    }

    div[data-testid="stRadio"] > label {
        color: #ffffff !important;
        font-size: 20px !important;
        font-weight: 800 !important;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] {
        gap: 12px !important;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] label {
        background: linear-gradient(180deg, #b00000, #750000) !important;
        border: 2px solid #ffffff !important;
        border-radius: 14px !important;
        padding: 14px 16px !important;
        margin-bottom: 10px !important;
        color: #ffffff !important;
        box-shadow: 0 0 10px rgba(255,255,255,0.22);
    }

    div[data-testid="stRadio"] div[role="radiogroup"] label:hover {
        background: linear-gradient(180deg, #dc0000, #8b0000) !important;
        border: 2px solid #ffdd33 !important;
        transform: scale(1.01);
    }

    div[data-testid="stRadio"] div[role="radiogroup"] label p {
        color: #ffffff !important;
        font-size: 21px !important;
        font-weight: 800 !important;
        line-height: 1.35 !important;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] label span {
        color: #ffffff !important;
    }

    div[data-testid="stRadio"] svg {
        fill: #ffdd33 !important;
        color: #ffdd33 !important;
    }

    .stButton > button {
        width: 100%;
        border-radius: 14px;
        font-size: 20px;
        font-weight: 800;
        padding: 12px;
        border: 2px solid white;
        background: linear-gradient(180deg, #facc15, #f59e0b);
        color: #7f1d1d;
    }

    .stButton > button:hover {
        border: 2px solid #ffdd33;
        background: linear-gradient(180deg, #fde047, #f97316);
        color: #111827;
    }
</style>
""", unsafe_allow_html=True)

def iniciar_jogo():
    perguntas = random.sample(BANCO_PERGUNTAS, 10)
    perguntas_embaralhadas = []
    for p in perguntas:
        opcoes = p["opcoes"].copy()
        random.shuffle(opcoes)
        perguntas_embaralhadas.append({
            "pergunta": p["pergunta"],
            "opcoes": opcoes,
            "resposta": p["resposta"],
            "explicacao": p["explicacao"]
        })
    st.session_state.jogo_iniciado = True
    st.session_state.perguntas = perguntas_embaralhadas
    st.session_state.indice = 0
    st.session_state.pontos = 0
    st.session_state.respondido = False
    st.session_state.resposta_usuario = None
    st.session_state.parou = False
    st.session_state.tocar_som = True

def resetar():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()

def titulo_por_pontos(pontos):
    if pontos == 10:
        return "👑 Mestre da Dação"
    elif pontos >= 8:
        return "🏛️ Especialista em Obrigações"
    elif pontos >= 6:
        return "📚 Advogado Júnior"
    elif pontos >= 4:
        return "⚖️ Estagiário Jurídico"
    else:
        return "📖 Precisa revisar a matéria"

def premio_atual(pontos):
    if pontos <= 0:
        return "R$ 0"
    return PREMIOS[min(pontos - 1, len(PREMIOS) - 1)]

if st.session_state.get("tocar_som", False):
    tocar_audio()
    st.session_state.tocar_som = False

st.markdown('<div class="main-title">⚖️ SHOW DA DAÇÃO</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">O jogo jurídico da dação em pagamento</div>', unsafe_allow_html=True)

if "jogo_iniciado" not in st.session_state:
    col_esq, col_dir = st.columns([2, 1])
    with col_esq:
        st.markdown("""
        <div class="question-box">
            Bem-vindo ao SHOW DA DAÇÃO!<br><br>
            Responda 10 perguntas aleatórias sobre dação em pagamento e tente conquistar o título de Mestre da Dação.
        </div>
        """, unsafe_allow_html=True)
        st.write("### Regras")
        st.write("- São **10 perguntas aleatórias** por partida.")
        st.write("- Cada pergunta tem alternativas.")
        st.write("- Cada acerto vale **1 ponto**.")
        st.write("- Ao final, você recebe uma pontuação e um título jurídico.")
        st.write("- O foco é somente **dação em pagamento**.")
        if st.button("🚀 COMEÇAR O JOGO"):
            iniciar_jogo()
            st.rerun()
    with col_dir:
        st.markdown("""
        <div class="score-box">
            <div class="small-label">Prêmio máximo</div>
            <div class="score-number">R$ 1 MILHÃO</div>
            <div class="small-label">Título máximo: Mestre da Dação</div>
        </div>
        """, unsafe_allow_html=True)
    st.stop()

if st.session_state.indice >= 10 or st.session_state.parou:
    pontos = st.session_state.pontos
    titulo = titulo_por_pontos(pontos)
    premio = premio_atual(pontos)
    st.markdown(f"""
    <div class="final-box">
        <div class="final-title">🏆 SHOW DA DAÇÃO FINALIZADO</div>
        <div class="final-score">{pontos}/10</div>
        <h2>Prêmio simbólico: {premio}</h2>
        <h2>{titulo}</h2>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    st.progress(pontos / 10)
    if pontos == 10:
        st.balloons()
        st.success("Perfeito! Você acertou todas as perguntas.")
    elif pontos >= 7:
        st.success("Excelente desempenho. Você domina bem a dação em pagamento.")
    elif pontos >= 5:
        st.warning("Bom resultado. Revise evicção, artigos 357, 358 e 359.")
    else:
        st.error("É melhor revisar o conteúdo antes da apresentação.")
    if st.button("🔄 JOGAR NOVAMENTE"):
        resetar()
    st.stop()

pergunta_atual = st.session_state.perguntas[st.session_state.indice]
numero = st.session_state.indice + 1
pontos = st.session_state.pontos

col_esq, col_dir = st.columns([3, 1])

with col_dir:
    st.markdown(f"""
    <div class="score-box">
        <div class="small-label">Pergunta</div>
        <div class="score-number">{numero}/10</div>
        <div class="small-label">Pontuação</div>
        <div class="score-number">{pontos}</div>
        <div class="small-label">Prêmio atual</div>
        <h2 style="color:#ffdd33;">{premio_atual(pontos)}</h2>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    st.progress(numero / 10)

with col_esq:
    st.markdown(f"""
    <div class="question-box">
        PERGUNTA #{numero}<br><br>
        {pergunta_atual["pergunta"]}
    </div>
    """, unsafe_allow_html=True)

    resposta = st.radio(
        "Escolha uma alternativa:",
        pergunta_atual["opcoes"],
        index=None,
        key=f"resposta_{st.session_state.indice}"
    )

    col1, col2 = st.columns(2)

    with col1:
        if not st.session_state.respondido:
            if st.button("✅ CONFIRMAR RESPOSTA"):
                if resposta is None:
                    st.warning("Escolha uma alternativa antes de responder.")
                else:
                    st.session_state.respondido = True
                    st.session_state.resposta_usuario = resposta
                    if resposta == pergunta_atual["resposta"]:
                        st.session_state.pontos += 1
                    st.rerun()

    with col2:
        if not st.session_state.respondido:
            if st.button("🛑 PARAR"):
                st.session_state.parou = True
                st.rerun()

    if st.session_state.respondido:
        if st.session_state.resposta_usuario == pergunta_atual["resposta"]:
            st.markdown('<div class="result-good">✅ RESPOSTA CERTA!</div>', unsafe_allow_html=True)
            st.balloons()
        else:
            st.markdown('<div class="result-bad">❌ RESPOSTA ERRADA!</div>', unsafe_allow_html=True)

        st.write("### Explicação")
        st.info(pergunta_atual["explicacao"])
        st.write(f"**Resposta correta:** {pergunta_atual['resposta']}")

        if st.button("➡️ PRÓXIMA PERGUNTA"):
            st.session_state.indice += 1
            st.session_state.respondido = False
            st.session_state.resposta_usuario = None
            st.session_state.tocar_som = True
            st.rerun()

st.divider()

with st.expander("📚 Revisão rápida: o que é dação em pagamento?"):
    st.write("""
    **Dação em pagamento** é uma forma de extinção da obrigação em que o credor aceita receber
    prestação diferente daquela originalmente pactuada.

    Pontos essenciais:

    - O devedor oferece algo diverso;
    - O credor precisa aceitar;
    - A obrigação é extinta com a entrega aceita;
    - Se houver evicção, a obrigação original pode voltar;
    - Se a coisa for avaliada pelas partes, podem incidir regras da compra e venda;
    - Se envolver título de crédito, aproxima-se da cessão de crédito.
    """)
