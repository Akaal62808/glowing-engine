import streamlit as st
import streamlit.components.v1 as components

html_code = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
body {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    background: linear-gradient(135deg, #ff9a9e, #fad0c4);
    padding: 10px;
    min-height: 100vh;
    margin: 0;
    overflow-x: hidden;
    font-family: Arial, sans-serif;
}

.book {
    width: 95%;
    max-width: 500px;
    height: 400px;
    position: relative;
    perspective: 1500px;
}

.page {
    width: 100%;
    height: 100%;
    position: absolute;
    display: flex;
    justify-content: center;
    align-items: center;
}

.content {
    width: 92%;
    height: 90%;
    display: flex;
    justify-content: space-between;
    gap: 10px;
}

.left, .right {
    width: 50%;
    height: 100%;
    padding: 15px;
    box-sizing: border-box;
    background: #ffe6ea;
    border-radius: 15px;
}

.left {
    border-right: 2px solid #ff8fa3;
}

h2 {
    color: #ff4d6d;
}

p {
    font-size: 16px;
    color: #444;
}

button {
    margin-top: 30px;
    padding: 12px 28px;
    border: none;
    background: linear-gradient(135deg, #ff4d6d, #ff758f);
    color: white;
    border-radius: 25px;
    font-size: 16px;
    cursor: pointer;
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

</style>
</head>

<body>

<div class="book">
    <div class="page">
        <div class="content">

            <div class="left">
                <h2>✨ Wishes ✨</h2>
                <p>
                Rabb kare tere sapne pure hon 🌸<br><br>
                Teri life vich hamesha khushiyan aavan 💕
                </p>
            </div>

            <div class="right">
                <h2>💖 Stay Happy</h2>
                <p>
                Tu hamesha hassdi reh ✨<br><br>
                Tu meri strongest support ae ❤️
                </p>
            </div>

        </div>
    </div>
</div>

<button onclick="nextPage()">Next ➡️</button>

<script>
function nextPage() {
    alert("Next page coming soon 😄");
}
</script>

</body>
</html>
"""

components.html(html_code, height=500)
