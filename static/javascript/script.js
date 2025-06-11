
const submeter_texto = async () => {
    const texto_digitado = document.getElementById("texto").value
    const etiqueta = document.getElementById("etiqueta").value
    const requisicao = "http://127.0.0.1:8000/submeter_texto"
    const dados = {"texto" : texto_digitado, "etiqueta": etiqueta}

    const opcoes_requisicao = {
        method : "POST",
        headers : {
            'Content-Type' : 'application/json',
        },
        body : JSON.stringify(dados)
    };

    try{
        const resposta = await fetch(requisicao, opcoes_requisicao)
        if(resposta.ok) {
            const avaliacao_recebida = await resposta.json()
            const div_avaliacao = document.getElementById('display_avaliacao')
            div_avaliacao.textContent = avaliacao_recebida.avaliacao 
        }
        else{
            throw new Error(`Erro na submissão do texto. Status: ${resposta.status}`);
        }
    }
    catch(erro) {
        console.error("Erro na submissão. Log: ", erro);
    }
    
}