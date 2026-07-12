let board = ["", "", "", "", "", "", "", "", ""];
let currentPlayer = "X";
let gameActive = true;
let scores = { X: 0, O: 0, Tie: 0 };

const boardElement = document.getElementById("board");
const statusElement = document.getElementById("status");
const scoreX = document.getElementById("scoreX");
const scoreO = document.getElementById("scoreO");
const scoreTie = document.getElementById("scoreTie");

function renderBoard() {
  boardElement.innerHTML = "";
  board.forEach((cell, index) => {
    const cellElement = document.createElement("div");
    cellElement.classList.add("cell");
    cellElement.textContent = cell;
    cellElement.addEventListener("click", () => makeMove(index));
    boardElement.appendChild(cellElement);
  });
}

function makeMove(index) {
  if (board[index] === "" && gameActive) {
    board[index] = currentPlayer;
    if (checkWinner()) {
      statusElement.textContent = `🎉 Player ${currentPlayer} wins!`;
      scores[currentPlayer]++;
      updateScores();
      gameActive = false;
    } else if (board.every(cell => cell !== "")) {
      statusElement.textContent = "🤝 It's a tie!";
      scores.Tie++;
      updateScores();
      gameActive = false;
    } else {
      currentPlayer = currentPlayer === "X" ? "O" : "X";
      statusElement.textContent = `Player ${currentPlayer}'s turn`;
    }
    renderBoard();
  }
}

function checkWinner() {
  const winConditions = [
    [0,1,2],[3,4,5],[6,7,8],
    [0,3,6],[1,4,7],[2,5,8],
    [0,4,8],[2,4,6]
  ];
  return winConditions.some(condition =>
    condition.every(index => board[index] === currentPlayer)
  );
}

function resetGame() {
  board = ["", "", "", "", "", "", "", "", ""];
  currentPlayer = "X";
  gameActive = true;
  statusElement.textContent = "Player X's turn";
  renderBoard();
}

function updateScores() {
  scoreX.textContent = scores.X;
  scoreO.textContent = scores.O;
  scoreTie.textContent = scores.Tie;
}

renderBoard();
statusElement.textContent = "Player X's turn";