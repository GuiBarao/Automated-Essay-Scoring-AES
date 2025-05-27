
submissao = async () => {
    const texto_digitado = document.getElementById('campo_textual').value
    const requisicao = "http://127.0.0.1:8000/submeter_texto"
    const nome_usuario = null
    const dados = {texto : texto_digitado, usuario : nome_usuario}

    const opcoes_requisicao = {
        method : "POST",
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRFToken': csrftoken
        },
        body : JSON.stringify(dados)
    };

    try{
        const resposta = await fetch(requisicao, opcoes_requisicao)
        if(resposta.ok) {
            const avaliacao_recebida = await resposta.json()
            const div_avaliacao = document.getElementById('avaliacao')
            div_avaliacao.textContent = JSON.stringify(avaliacao_recebida, null, 4)
        }
        else{
            throw new Error(`Erro na submissão do texto. Status: ${resposta.status}`);
        }
    }
    catch(erro) {
        console.error("Erro na submissão. Log: ", erro);
    }
    
}