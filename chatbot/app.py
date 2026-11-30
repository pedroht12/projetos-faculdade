from flask import Flask, jsonify, render_template, request


app = Flask(__name__)


# Respostas do chatbot
def responder(mensagem):
    mensagem = mensagem.lower().strip()

    if "oi" in mensagem or "olá" in mensagem or "ola" in mensagem:
        return "Olá! 👋 Sou o ChatEdu. Como posso ajudar você?"

    elif "quem é você" in mensagem or "quem e voce" in mensagem:
        return "Sou o ChatEdu, um chatbot desenvolvido para auxiliar estudantes com dúvidas escolares."

    elif "matemática" in mensagem or "matematica" in mensagem:
        return "Posso ajudar com dúvidas de Matemática. Você pode enviar sua pergunta ou o assunto que está estudando."

    elif "python" in mensagem:
        return "Python é uma linguagem de programação conhecida por sua simplicidade e muito utilizada em desenvolvimento web, automação, dados e inteligência artificial."

    elif "flask" in mensagem:
        return "Flask é um framework web desenvolvido em Python. Ele permite criar aplicações web de forma simples e leve."

    elif "prova" in mensagem:
        return "Para informações sobre provas, consulte o calendário da sua instituição ou verifique com seu professor."

    elif "atividade" in mensagem:
        return "Para saber sobre atividades, verifique as tarefas disponibilizadas pelo professor ou pelo ambiente virtual da instituição."

    elif "horário" in mensagem or "horario" in mensagem:
        return "Os horários das aulas podem variar de acordo com a turma. Consulte o horário disponibilizado pela instituição."

    elif "professor" in mensagem:
        return "Para encontrar informações sobre professores, consulte o sistema acadêmico ou os canais oficiais da instituição."

    elif "obrigado" in mensagem or "obrigada" in mensagem:
        return "Por nada! 😊 Estou aqui para ajudar."

    elif "tchau" in mensagem:
        return "Até mais! 👋 Bons estudos!"

    else:
        return "Ainda não tenho uma resposta específica para essa pergunta. Tente perguntar sobre matérias, provas, atividades, horários ou programação."


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    dados = request.get_json(silent=True) or {}
    mensagem = dados.get("mensagem", "")

    return jsonify({
        "resposta": responder(mensagem)
    })


if __name__ == "__main__":
    app.run(debug=True)
