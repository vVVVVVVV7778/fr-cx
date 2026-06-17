<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jogo da Velha</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

<div class="container">

    <div class="placar">
        <div>X: <span id="placarX">0</span></div>
        <div>O: <span id="placarO">0</span></div>
    </div>

    <div class="tabuleiro" id="tabuleiro">
        <div class="casa" data-index="0"></div>
        <div class="casa" data-index="1"></div>
        <div class="casa" data-index="2"></div>
        <div class="casa" data-index="3"></div>
        <div class="casa" data-index="4"></div>
        <div class="casa" data-index="5"></div>
        <div class="casa" data-index="6"></div>
        <div class="casa" data-index="7"></div>
        <div class="casa" data-index="8"></div>
    </div>

    <div class="mensagem" id="mensagem">
        Vez do jogador X
    </div>

    <button onclick="reiniciarJogo()">
        Nova Partida
    </button>

</div>

<script src="script.js"></script>

</body>
</html>body{
    margin:0;
    min-height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    font-family:Arial,sans-serif;

    background:url("fundo.webp") center center;
    background-size:cover;
}

.container{
    background:rgba(255,255,255,0.92);

    padding:30px;

    border-radius:30px;

    text-align:center;

    box-shadow:0 0 25px rgba(0,0,0,0.3);
}

.placar{
    display:flex;

    justify-content:space-around;

    font-size:28px;

    margin-bottom:20px;

    color:#5b57a6;

    font-weight:bold;
}

.tabuleiro{
    display:grid;

    grid-template-columns:repeat(3,120px);

    gap:8px;

    justify-content:center;
}

.casa{
    width:120px;

    height:120px;

    background:#ffffff;

    border:4px solid #5b57a6;

    border-radius:15px;

    display:flex;

    justify-content:center;

    align-items:center;

    cursor:pointer;

    transition:0.2s;
}

.casa:hover{
    transform:scale(1.05);

    background:#f5f3ff;
}

.casa img{
    width:80px;

    height:80px;

    animation:aparecer .2s ease;
}

@keyframes aparecer{
    from{
        transform:scale(0);
    }

    to{
        transform:scale(1);
    }
}

.mensagem{
    margin-top:20px;

    font-size:24px;

    color:#5b57a6;

    font-weight:bold;
}

button{
    margin-top:20px;

    padding:12px 30px;

    font-size:18px;

    border:none;

    border-radius:15px;

    background:#e2b400;

    color:white;

    cursor:pointer;
}

button:hover{
    opacity:.9;
}const casas = document.querySelectorAll(".casa");

const mensagem = document.getElementById("mensagem");

const placarX = document.getElementById("placarX");

const placarO = document.getElementById("placarO");

let jogador = "X";

let jogo = ["","","","","","","","",""];

let pontosX = 0;

let pontosO = 0;

const combinacoes = [
    [0,1,2],
    [3,4,5],
    [6,7,8],

    [0,3,6],
    [1,4,7],
    [2,5,8],

    [0,4,8],
    [2,4,6]
];

casas.forEach(casa=>{
    casa.addEventListener("click",jogar);
});

function jogar(){

    const indice = this.dataset.index;

    if(jogo[indice] !== "") return;

    jogo[indice] = jogador;

    if(jogador === "X"){
        this.innerHTML =
            '<img src="x.png" alt="X">';
    }else{
        this.innerHTML =
            '<img src="o.png" alt="O">';
    }

    if(verificarVitoria()){

        mensagem.innerHTML =
            `Jogador ${jogador} venceu!`;

        if(jogador==="X"){
            pontosX++;
            placarX.textContent=pontosX;
        }else{
            pontosO++;
            placarO.textContent=pontosO;
        }

        setTimeout(limparTabuleiro,1500);

        return;
    }

    if(!jogo.includes("")){

        mensagem.innerHTML =
            "Empate!";

        setTimeout(limparTabuleiro,1500);

        return;
    }

    jogador = jogador==="X" ? "O" : "X";

    mensagem.innerHTML =
        `Vez do jogador ${jogador}`;
}

function verificarVitoria(){

    return combinacoes.some(comb=>{

        return comb.every(pos=>
            jogo[pos]===jogador
        );

    });
}

function limparTabuleiro(){

    jogo = ["","","","","","","","",""];

    casas.forEach(casa=>{
        casa.innerHTML="";
    });

    jogador="X";

    mensagem.innerHTML =
        "Vez do jogador X";
}

function reiniciarJogo(){

    pontosX=0;

    pontosO=0;

    placarX.textContent=0;

    placarO.textContent=0;

    limparTabuleiro();
}