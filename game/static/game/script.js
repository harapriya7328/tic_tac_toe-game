const boardElement = document.getElementById("board");

let board = [' ',' ',' ',' ',' ',' ',' ',' ',' '];
let gameOver = false;

function createBoard(){

    boardElement.innerHTML = "";

    board.forEach((cell,index)=>{

        const div = document.createElement("div");
        div.classList.add("cell");

        div.innerText = cell;

        div.addEventListener("click", ()=>playerMove(index));

        boardElement.appendChild(div);
    });
}

function playerMove(index){

    if(board[index] !== ' ' || gameOver){
        return;
    }

    board[index] = 'X';

    createBoard();

    if(checkWinner('X')){
        alert("You Win!");
        gameOver = true;
        return;
    }

    if(isDraw()){
        alert("Draw!");
        return;
    }

    fetch('/ai-move/',{
        method:'POST',
        headers:{
            'Content-Type':'application/json'
        },
        body:JSON.stringify({
            board:board
        })
    })

    .then(response=>response.json())

    .then(data=>{

        board[data.move] = 'O';

        createBoard();

        if(checkWinner('O')){
            alert("AI Wins!");
            gameOver = true;
            return;
        }

        if(isDraw()){
            alert("Draw!");
        }
    });
}

function checkWinner(player){

    const wins = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,4,8],
        [2,4,6]
    ];

    return wins.some(combination =>
        combination.every(index => board[index] === player)
    );
}

function isDraw(){
    return !board.includes(' ');
}

function restartGame(){
    board = [' ',' ',' ',' ',' ',' ',' ',' ',' '];
    gameOver = false;
    createBoard();
}

createBoard();