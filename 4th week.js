// scripts.js
const rows = 6;
const columns = 7;
let board = [];
let currentPlayer = 'red';

function createBoard() {
    const boardElement = document.getElementById('board');
    boardElement.innerHTML = '';

    for (let r = 0; r < rows; r++) {
        board[r] = [];
        for (let c = 0; c < columns; c++) {
            board[r][c] = null;
            const cell = document.createElement('div');
            cell.classList.add('cell');
            cell.addEventListener('click', () => placeDisc(c));
            boardElement.appendChild(cell);
        }
    }
}

function placeDisc(column) {
    for (let r = rows - 1; r >= 0; r--) {
        if (!board[r][column]) {
            board[r][column] = currentPlayer;
            updateBoard();
            if (checkWin(r, column)) {
                alert(`${currentPlayer.toUpperCase()} wins!`);
                resetGame();
            } else {
                currentPlayer = currentPlayer === 'red' ? 'yellow' : 'red';
            }
            break;
        }
    }
}

function updateBoard() {
    const boardElement = document.getElementById('board');
    const cells = boardElement.children;

    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < columns; c++) {
            const cell = cells[r * columns + c];
            if (board[r][c]) {
                cell.classList.add(board[r][c]);
            } else {
                cell.className = 'cell';
            }
        }
    }
}

function checkWin(row, column) {
    return (
        checkDirection(row, column, 1, 0) ||
        checkDirection(row, column, 0, 1) ||
        checkDirection(row, column, 1, 1) ||
        checkDirection(row, column, 1, -1)
    );
}

function checkDirection(row, column, rowDir, colDir) {
    let count = 0;
    for (let i = -3; i <= 3; i++) {
        const r = row + i * rowDir;
        const c = column + i * colDir;
        if (r >= 0 && r < rows && c >= 0 && c < columns && board[r][c] === currentPlayer) {
            count++;
            if (count === 4) return true;
        } else {
            count = 0;
        }
    }
    return false;
}

function resetGame() {
    currentPlayer = 'red';
    createBoard();
}

createBoard();
