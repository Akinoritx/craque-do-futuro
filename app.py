import streamlit as st
import random
import json

st.set_page_config(page_title="Craque do Futuro ⚽", layout="wide")

# ================= SAVE =================
def salvar():
    with open("save.json", "w") as f:
        json.dump(dict(st.session_state), f)

def carregar():
    try:
        with open("save.json", "r") as f:
            data = json.load(f)
            for k, v in data.items():
                st.session_state[k] = v
    except:
        pass

carregar()

# ================= LISTAS =================
jogadores_brasil = ["Pedro","Hulk","Gabigol","Cano","Calleri","Veiga","Paulinho","Rony","Dudu","Arrascaeta"]
jogadores_europa = ["Mbappé","Haaland","Bellingham","Vinicius Jr","Kane","Salah","De Bruyne","Griezmann"]

times = {
    "Flamengo":0.6,"Palmeiras":0.65,
    "Real Madrid":0.8,"Barcelona":0.75,"Manchester City":0.85
}

times_brasil = ["Flamengo","Palmeiras"]

# ================= INIT =================
if "iniciado" not in st.session_state:
    st.session_state.iniciado = False
    st.session_state.nome = ""
    st.session_state.idade = 14
    st.session_state.ano = 2026
    st.session_state.stats = {"Chute":30,"Drible":30,"Passe":30,"Finalização":30}
    st.session_state.gols_total = 0
    st.session_state.gols_temporada = 0
    st.session_state.titulos = 0
    st.session_state.dinheiro = 0
    st.session_state.treinos = 3
    st.session_state.current_team = None
    st.session_state.posicao = None
    st.session_state.historico = []
    st.session_state.propostas = []
    st.session_state.moral = 100
    st.session_state.lesao = 0
    st.session_state.rival_nome = random.choice(jogadores_europa)
    st.session_state.rival_gols = 0
    st.session_state.contrato = {"clube":None,"salario":0,"anos":0}

# ================= MENU =================
menu = st.sidebar.radio("Menu", ["🏠 Início","🎮 Partida","📊 Carreira","📞 Transferências"])

# ================= INICIO =================
if not st.session_state.iniciado:
    st.title("Craque do Futuro ⚽")

    nome = st.text_input("Nome")
    pos = st.selectbox("Posição",["Atacante","Meia","Ponta"])

    if st.button("Começar"):
        st.session_state.nome = nome
        st.session_state.posicao = pos
        st.session_state.iniciado = True
        salvar()
        st.rerun()

# ================= PARTIDA =================
elif menu == "🎮 Partida":

    st.header(f"{st.session_state.nome} | {st.session_state.idade} anos")

    overall = int(sum(st.session_state.stats.values())/len(st.session_state.stats))
    st.metric("Overall", overall)

    st.write(f"💰 ${st.session_state.dinheiro}")
    st.write(f"🏆 {st.session_state.titulos} títulos")
    st.write(f"🏋️ Treinos restantes: {st.session_state.treinos}/3")

    # TREINO LIMITADO
    if st.session_state.treinos > 0:
        if st.button("Treinar"):
            stat = random.choice(list(st.session_state.stats.keys()))
            valor = st.session_state.stats[stat]

            if valor < 50:
                aumento = random.randint(5,10)
            elif valor < 80:
                aumento = random.randint(2,5)
            else:
                aumento = random.randint(1,2)

            st.session_state.stats[stat] = min(100, valor + aumento)
            st.session_state.treinos -= 1

            salvar()
            st.success(f"{stat} melhorou!")

    # LESÃO
    if st.session_state.lesao > 0:
        st.error(f"🤕 Lesionado ({st.session_state.lesao} jogos)")
        st.session_state.lesao -= 1

    elif st.button("Jogar Partida"):

        st.session_state.treinos = 3

        prob = random.random()

        if prob > 0.5:
            gols = random.randint(1,2)
            st.success(f"⚽ {gols} gol(s)!")
            st.session_state.gols_total += gols
            st.session_state.gols_temporada += gols
        else:
            st.warning("Partida ruim")

        # rival
        st.session_state.rival_gols += random.randint(0,2)

        # dinheiro
        st.session_state.dinheiro += random.randint(1000,5000)

        # lesão chance
        if random.random() < 0.1:
            st.session_state.lesao = random.randint(1,3)

        salvar()

    # rival
    st.subheader("🔥 Rival")
    st.write(f"{st.session_state.rival_nome}: {st.session_state.rival_gols} gols")

# ================= CARREIRA =================
elif menu == "📊 Carreira":

    st.subheader("📊 Estatísticas")
    st.metric("Gols", st.session_state.gols_total)
    st.metric("Títulos", st.session_state.titulos)

    st.subheader("📄 Contrato")
    st.write(st.session_state.contrato)

    st.subheader("Histórico")
    st.table(st.session_state.historico)

# ================= TRANSFERÊNCIAS =================
elif menu == "📞 Transferências":

    st.subheader("📞 Mercado")

    if not st.session_state.propostas:
        st.info("Sem propostas")
    else:
        for i,p in enumerate(st.session_state.propostas):
            st.write(f"{p['clube']} - ${p['salario']}")

            if st.button(f"Aceitar {i}"):
                st.session_state.current_team = p['clube']
                st.session_state.contrato = {
                    "clube":p['clube'],
                    "salario":p['salario'],
                    "anos":random.randint(2,5)
                }
                st.session_state.propostas = []
                salvar()
                st.success("Contrato assinado!")

# ================= AVANÇAR =================
if st.button("Avançar Temporada"):

    st.session_state.idade += 1
    st.session_state.ano += 1

    # salvar histórico
    st.session_state.historico.append({
        "ano":st.session_state.ano,
        "gols":st.session_state.gols_temporada
    })

    st.session_state.gols_temporada = 0

    # propostas
    if random.random() < 0.7:
        for _ in range(random.randint(1,3)):
            st.session_state.propostas.append({
                "clube":random.choice(list(times.keys())),
                "salario":random.randint(5000,20000)
            })

    salvar()
    st.rerun()
