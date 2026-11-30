const campoMensagem = document.getElementById("campoMensagem");
const mensagens = document.getElementById("mensagens");


// Enviar mensagem ao pressionar Enter
campoMensagem.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        enviarMensagem();
    }

});


// Função para enviar mensagem
async function enviarMensagem() {

    const mensagem = campoMensagem.value.trim();

    if (mensagem === "") {
        return;
    }


    // Mostra mensagem do usuário
    adicionarMensagem(mensagem, "usuario");


    // Limpa o campo
    campoMensagem.value = "";


    try {

        const resposta = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                mensagem: mensagem
            })

        });


        const dados = await resposta.json();


        // Mostra resposta do chatbot
        adicionarMensagem(dados.resposta, "bot");


    } catch (erro) {

        adicionarMensagem(
            "Desculpe, ocorreu um erro ao tentar responder.",
            "bot"
        );

        console.error(erro);

    }

}


// Adiciona mensagem na tela
function adicionarMensagem(texto, tipo) {

    const divMensagem = document.createElement("div");

    divMensagem.classList.add("mensagem", tipo);


    const avatar = document.createElement("div");

    avatar.classList.add("avatar");

    avatar.textContent = tipo === "bot" ? "🤖" : "👤";


    const divTexto = document.createElement("div");

    divTexto.classList.add("texto");

    divTexto.textContent = texto;


    divMensagem.appendChild(avatar);

    divMensagem.appendChild(divTexto);


    mensagens.appendChild(divMensagem);


    // Rola automaticamente para a última mensagem
    mensagens.scrollTop = mensagens.scrollHeight;

}


// Perguntas dos botões
function perguntar(pergunta) {

    campoMensagem.value = pergunta;

    enviarMensagem();

}
