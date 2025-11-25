function appendToDisplay(value) {
    document.getElementById("display").value += value;
}

function clearDisplay() {
    document.getElementById("display").value = "";
}

function deleteLast() {
    let display = document.getElementById("display");
    display.value = display.value.slice(0, -1); // Remove the last character
}

function calculateResult() {
    let expression = document.getElementById("display").value;

    expression = expression.replace("sqrt(", "Math.sqrt(");
    expression = expression.replace("**", "^");

    try {
        let result = eval(expression);
        if (result === Infinity || result === -Infinity || isNaN(result)) {
            document.getElementById("display").value = "Error";
        } else {
            document.getElementById("display").value = result;
        }
    } catch (error) {
        document.getElementById("display").value = "Error";
    }
}
