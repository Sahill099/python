
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Sahil Arora | Portfolio</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            background: #0b1020;
            color: #eef2ff;
            line-height: 1.6;
        }

        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 8%;
            background: #10182b;
            position: sticky;
            top: 0;
            z-index: 100;
            border-bottom: 1px solid #263653;
        }

        .logo {
            font-size: 25px;
            font-weight: bold;
            color: #38bdf8;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin-left: 25px;
            transition: 0.3s;
        }

        nav a:hover {
            color: #38bdf8;
        }

        .hero {
            min-height: 85vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            padding: 80px 8%;
            background:
                radial-gradient(circle at 80% 20%,
                #18345a, transparent 40%);
        }

        .tag {
            color: #38bdf8;
            font-weight: bold;
            letter-spacing: 2px;
        }

        h1 {
            font-size: 65px;
            margin: 20px 0;
            line-height: 1.2;
        }

        h1 span {
            color: #38bdf8;
        }

        .intro {
            color: #b8c4d9;
            max-width: 650px;
            font-size: 18px;
        }

        .buttons {
            margin-top: 30px;
        }

        .btn {
            display: inline-block;
            padding: 13px 24px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: bold;
            margin-right: 12px;
            transition: 0.3s;
        }

        .primary {
            background: #38bdf8;
            color: #07111f;
        }

        .secondary {
            border: 1px solid #52617d;
            color: white;
        }

        .btn:hover {
            transform: translateY(-4px);
        }

        section {
            padding: 80px 8%;
        }

        .section-title {
            font-size: 35px;
            margin-bottom: 15px;
        }

        .muted {
            color: #aab7cc;
            max-width: 700px;
        }

        .cards {
            display: grid;
            grid-template-columns:
                repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            margin-top: 30px;
        }

        .card {
            background: #121b31;
            border: 1px solid #263653;
            border-radius: 15px;
            padding: 25px;
            transition: 0.3s;
        }

        .card:hover {
            transform: translateY(-7px);
            border-color: #38bdf8;
        }

        .card h3 {
            color: #38bdf8;
            margin-bottom: 12px;
        }

        .contact {
            background: #101a2e;
            text-align: center;
        }

        .contact p {
            color: #b8c4d9;
            margin: 15px 0 25px;
        }

        footer {
            text-align: center;
            padding: 25px;
            color: #8290a8;
            border-top: 1px solid #263653;
        }

        @media (max-width: 600px) {
            nav {
                padding: 15px 5%;
            }

            nav a {
                margin-left: 10px;
                font-size: 13px;
            }

            h1 {
                font-size: 42px;
            }

            section, .hero {
                padding-left: 6%;
                padding-right: 6%;
            }
        }
    </style>
</head>

<body>

    <!-- Navigation -->
    <nav>
        <div class="logo">SA.</div>

        <div>
            <a href="#about">About</a>
            <a href="#skills">Skills</a>
            <a href="#contact">Contact</a>
        </div>
    </nav>

    <!-- Hero Section -->
    <header class="hero">

        <div class="tag">
            BCA GRADUATE | TECH ENTHUSIAST
        </div>

        <h1>
            Hi, I'm <span>Sahil Arora.</span>
        </h1>

        <p class="intro">
            Aspiring Cloud & DevOps Engineer,
            Tech Enthusiast and Always Learning.
            Passionate about technology and
            building useful digital experiences.
        </p>

        <div class="buttons">
            <a href="#contact" class="btn primary">
                Contact Me
            </a>

            <a href="#about" class="btn secondary">
                Explore More
            </a>
        </div>

    </header>

    <!-- About Section -->
    <section id="about">

        <h2 class="section-title">About Me</h2>

        <p class="muted">
            I'm a BCA graduate with an interest in
            Cloud Computing and DevOps.

            I enjoy learning new technologies,
            exploring software development and
            improving my technical skills.
            My goal is to build a successful career
            in the IT industry.
        </p>

    </section>

    <!-- Skills Section -->
    <section id="skills">

        <h2 class="section-title">
            My Interests
        </h2>

        <p class="muted">
            Technologies and fields I am
            interested in exploring.
        </p>

        <div class="cards">

            <div class="card">
                <h3>Cloud Computing</h3>
                <p class="muted">
                    Exploring cloud platforms,
                    infrastructure and deployment.
                </p>
            </div>

            <div class="card">
                <h3>DevOps</h3>
                <p class="muted">
                    Learning automation, CI/CD
                    and development workflows.
                </p>
            </div>

            <div class="card">
                <h3>Web Development</h3>
                <p class="muted">
                    Creating responsive websites
                    and learning modern technologies.
                </p>
            </div>

        </div>

    </section>

    <!-- Contact Section -->
    <section class="contact" id="contact">

        <h2 class="section-title">
            Let's Connect
        </h2>

        <p>
            Have an opportunity or project?
            Feel free to contact me.
        </p>

        <a href="mailto:Sahilarora3584@gmail.com"
           class="btn primary">
            Send Me an Email
        </a>

    </section>

    <!-- Footer -->
    <footer>
        © 2026 Sahil Arora.
        All Rights Reserved.
    </footer>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(PAGE)


if __name__ == "__main__":
    app.run(debug=True)
