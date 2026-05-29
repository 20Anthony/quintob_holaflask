from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi Página Flask</title>

    <style>
        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
            font-family: Arial, Helvetica, sans-serif;
        }

        body{
            height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
            background: linear-gradient(135deg, #1e3c72, #2a5298);
            overflow:hidden;
        }

        .card{
            width: 420px;
            padding: 40px;
            border-radius: 20px;
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            color: white;
            text-align:center;
            box-shadow: 0 8px 32px rgba(0,0,0,0.3);
            animation: aparecer 1s ease;
        }

        .card h1{
            font-size: 40px;
            margin-bottom: 15px;
        }

        .card p{
            font-size: 18px;
            line-height: 1.5;
            margin-bottom: 25px;
        }

        .btn{
            display:inline-block;
            padding: 14px 28px;
            background:white;
            color:#1e3c72;
            text-decoration:none;
            border-radius:30px;
            font-weight:bold;
            transition:0.3s;
        }

        .btn:hover{
            transform: scale(1.08);
            background:#dfe9f3;
        }

        @keyframes aparecer{
            from{
                opacity:0;
                transform: translateY(30px);
            }
            to{
                opacity:1;
                transform: translateY(0);
            }
        }

        .circulo{
            position:absolute;
            border-radius:50%;
            background: rgba(255,255,255,0.1);
            animation: flotar 8s infinite ease-in-out;
        }

        .c1{
            width:200px;
            height:200px;
            top:-50px;
            left:-50px;
        }

        .c2{
            width:300px;
            height:300px;
            bottom:-100px;
            right:-100px;
        }

        @keyframes flotar{
            0%{transform:translateY(0);}
            50%{transform:translateY(20px);}
            100%{transform:translateY(0);}
        }
    </style>
</head>
<body>

    <div class="circulo c1"></div>
    <div class="circulo c2"></div>

    <div class="card">
        <h1>🔥 Flask App</h1>
        <p>
            Página moderna creada con Flask y Python
            en un solo archivo <b>app.py</b>.
        </p>

        <a href="#" class="btn">Bienvenido</a>
    </div>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True, port=5000)