from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    # 1. TECH DATA LAYER (Your Official Details Updated)
    developer_name = "Faisalad Tech Solutions"
    developer_email = "faisalalmusa2777@gmail.com"
    
    # We store both of your active communication lines cleanly
    developer_phone1 = "08034607093"
    developer_phone2 = "07019475903"
    
    skills = [
        "Python Software Architecture", 
        "Data Science & Complex Analytics", 
        "Mathematical Modeling & Linear Logic", 
        "JavaScript / HTML / CSS Development", 
        "Algorithms & Computational Complexity",
        "Cybersecurity & Anonymous Routing (Tor)",
        "Database Design & API Integration"
    ]
    
    # 2. PRO CYBERFRONTEND LAYER (HTML, CSS, JavaScript)
    html_layout = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{{ name }} | Software Architect</title>
        
        <style>
            :root {
                --bg-main: #0b0f19;
                --bg-card: #131a2e;
                --accent-cyan: #00f2fe;
                --accent-pink: #4facfe;
                --text-bright: #f8fafc;
                --text-muted: #64748b;
                --neon-glow: rgba(0, 242, 254, 0.2);
            }

            * { box-sizing: border-box; margin: 0; padding: 0; }
            
            body { 
                font-family: 'Fira Code', 'Segoe UI', monospace; 
                background-color: var(--bg-main); 
                color: var(--text-bright); 
                line-height: 1.6; 
                padding-bottom: 60px;
                background-image: radial-gradient(rgba(0, 242, 254, 0.05) 1px, transparent 0);
                background-size: 24px 24px;
            }

            /* --- HERO GLASS TERMINAL --- */
            header { 
                background: linear-gradient(180deg, #0f172a 0%, var(--bg-main) 100%);
                padding: 100px 20px 60px 20px; 
                text-align: center; 
                border-bottom: 1px solid #1e293b;
                position: relative;
            }
            
            header::before {
                content: '';
                position: absolute;
                bottom: 0;
                left: 50%;
                transform: translateX(-50%);
                width: 200px;
                height: 2px;
                background: linear-gradient(90deg, transparent, var(--accent-cyan), transparent);
                box-shadow: 0 0 20px var(--accent-cyan);
            }

            header h1 { 
                font-size: 3.5rem; 
                font-weight: 800;
                background: linear-gradient(135deg, #ffffff 30%, var(--accent-cyan));
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 15px; 
                letter-spacing: -1px;
            }

            /* Terminal Typing Style text */
            .typing-container {
                font-size: 1.2rem;
                color: #a7f3d0;
                font-family: monospace;
                background: #020617;
                display: inline-block;
                padding: 8px 16px;
                border-radius: 6px;
                border: 1px solid #1e293b;
                box-shadow: inset 0 2px 4px rgba(0,0,0,0.6);
            }
            
            .cursor {
                animation: blink 1s infinite;
                color: var(--accent-cyan);
                font-weight: bold;
            }

            .container { max-width: 1100px; margin: 40px auto; padding: 0 24px; }
            
            h2 { 
                font-size: 1.5rem;
                color: var(--text-bright); 
                text-transform: uppercase;
                letter-spacing: 2px;
                margin-bottom: 25px; 
                display: flex;
                align-items: center;
                gap: 10px;
            }
            
            h2::before {
                content: '//';
                color: var(--accent-cyan);
                font-weight: bold;
            }
            
            /* --- TECH BADGES --- */
            .skills-list { display: flex; flex-wrap: wrap; gap: 12px; margin-bottom: 50px; }
            .skill-badge { 
                background-color: var(--bg-card); 
                color: #93c5fd; 
                padding: 10px 20px; 
                border-radius: 8px; 
                font-size: 0.9rem;
                font-weight: 500;
                border: 1px solid #1e293b;
                transition: all 0.3s ease;
            }
            .skill-badge:hover {
                border-color: var(--accent-cyan);
                box-shadow: 0 0 15px var(--neon-glow);
                color: var(--text-bright);
                transform: translateY(-2px);
            }
            
            /* --- CYBER GRID & CARDS --- */
            .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 25px; margin-bottom: 50px; }
            
            .card { 
                background-color: var(--bg-card); 
                padding: 30px; 
                border-radius: 12px; 
                border: 1px solid #1e293b;
                position: relative;
                overflow: hidden;
                cursor: pointer; 
                transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1); 
            }
            
            .card::before {
                content: '';
                position: absolute;
                top: 0; left: 0; width: 4px; height: 100%;
                background: linear-gradient(to bottom, var(--accent-cyan), var(--accent-pink));
                opacity: 0.5;
                transition: opacity 0.3s;
            }

            .card:hover { 
                transform: translateY(-5px) scale(1.01); 
                border-color: #334155;
                box-shadow: 0 10px 30px -10px rgba(0,0,0,0.7), 0 0 20px rgba(0, 242, 254, 0.1);
            }
            
            .card:hover::before { opacity: 1; }
            
            .card h3 { color: var(--text-bright); font-size: 1.3rem; margin-bottom: 12px; }
            .card p { color: #94a3b8; font-size: 0.95rem; line-height: 1.6; }
            
            .card-tech-stack {
                margin-top: 15px;
                display: flex;
                gap: 8px;
                font-size: 0.8rem;
                color: var(--accent-cyan);
                font-family: monospace;
            }

            /* --- PREMIUM CONTACT MATRICES --- */
            .contact-box { 
                background: linear-gradient(135deg, var(--bg-card), #0f172a); 
                border: 1px solid #1e293b; 
                padding: 35px; 
                border-radius: 14px; 
                display: flex; 
                flex-wrap: wrap;
                gap: 30px;
                justify-content: space-between;
                align-items: center;
            }
            
            .contact-info-wrapper { display: flex; flex-direction: column; gap: 15px; }
            
            .contact-item { display: flex; align-items: center; gap: 15px; font-size: 1.1rem; }
            .contact-item .label { font-weight: bold; color: var(--accent-cyan); font-family: monospace; text-transform: uppercase; font-size: 0.85rem; }
            .contact-item a { color: var(--text-bright); text-decoration: none; font-weight: 500; transition: all 0.2s; }
            .contact-item a:hover { color: var(--accent-cyan); }
            
            .terminal-btn {
                background: transparent;
                border: 1px solid var(--accent-cyan);
                color: var(--accent-cyan);
                padding: 12px 24px;
                font-family: monospace;
                border-radius: 6px;
                cursor: pointer;
                font-weight: bold;
                transition: all 0.3s;
            }
            .terminal-btn:hover {
                background: var(--accent-cyan);
                color: var(--bg-main);
                box-shadow: 0 0 20px var(--neon-glow);
            }

            footer { text-align: center; padding: 40px 20px; color: var(--text-muted); border-top: 1px solid #1e293b; margin-top: 80px; font-size: 0.85rem; }
            
            @keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0; } }
        </style>
    </head>
    <body>

        <header>
            <h1>{{ name }}</h1>
            <div class="typing-container">
                root@faisalad:~# <span id="typed-text"></span><span class="cursor">_</span>
            </div>
        </header>

        <div class="container">
            <h2>Core Technical Matrix</h2>
            <div class="skills-list">
                {% for skill in skills %}
                    <span class="skill-badge">{{ skill }}</span>
                {% endfor %}
            </div>

            <h2>Operational Repositories</h2>
            <div class="grid">
                <div class="card" onclick="runFeature('AI Scientific Calculator')">
                    <h3>AI-Powered Scientific Calculator</h3>
                    <p>Advanced algorithmic mathematical calculation system. Implements token-based arithmetic parsing and dynamic API integration layers for real-time functional evaluation.</p>
                    <div class="card-tech-stack">[ Python • APIs • MathEngine ]</div>
                </div>
                
                <div class="card" onclick="runFeature('Interactive Digital Capsule')">
                    <h3>Interactive Digital Multimedia Capsule</h3>
                    <p>A sophisticated custom multi-tier web application built with responsive front-end structures, structural script engines, auto-synchronized scrolling arrays, and active audio streaming elements.</p>
                    <div class="card-tech-stack">[ HTML5 • CSS3 Grid • Vanilla JS ]</div>
                </div>
            </div>

            <h2>Establish Secure Connection</h2>
            <div class="contact-box">
                <div class="contact-info-wrapper">
                    <div class="contact-item">
                        <span class="label">[SECURE_MAIL]:</span>
                        <a href="mailto:{{ email }}">{{ email }}</a>
                    </div>
                    <div class="contact-item">
                        <span class="label">[COMMS_LINE_1]:</span>
                        <a href="tel:{{ p1 }}">{{ p1 }}</a>
                    </div>
                    <div class="contact-item">
                        <span class="label">[COMMS_LINE_2]:</span>
                        <a href="tel:{{ p2 }}">{{ p2 }}</a>
                    </div>
                </div>
                <button class="terminal-btn" onclick="pingServer()">PING RUNTIME</button>
            </div>
        </div>

        <footer>
            <p>// RUNTIME BUILD V2.0.26 // SECURE SERVER SESSION ENABLED FOR {{ name }}</p>
        </footer>

        <script>
            // Live Terminal Typing Animation Effect
            const phrases = ["Software Developer", "Data Scientist", "Mathematical Modeler"];
            let phraseIdx = 0, charIdx = 0, isDeleting = false;
            const targetEl = document.getElementById("typed-text");

            function typeAnimation() {
                let currentPhrase = phrases[phraseIdx];
                if (isDeleting) {
                    targetEl.textContent = currentPhrase.substring(0, charIdx - 1);
                    charIdx--;
                } else {
                    targetEl.textContent = currentPhrase.substring(0, charIdx + 1);
                    charIdx++;
                }

                let speed = isDeleting ? 40 : 80;
                if (!isDeleting && charIdx === currentPhrase.length) {
                    speed = 2000; // Hold full word
                    isDeleting = true;
                } else if (isDeleting && charIdx === 0) {
                    isDeleting = false;
                    phraseIdx = (phraseIdx + 1) % phrases.length;
                    speed = 500; // Pause before typing next word
                }
                setTimeout(typeAnimation, speed);
            }
            
            // Fire typing sequence on system load
            document.addEventListener("DOMContentLoaded", () => setTimeout(typeAnimation, 500));

            // Custom Application Alerts
            function runFeature(projectName) {
                alert(">> Initializing system array... \\n>> Launching sandbox for: " + projectName + "\\n>> Pipeline Status: STABLE");
            }

            function pingServer() {
                alert(">> PING 127.0.0.1 (localhost): 64 bytes received.\\n>> Connection established safely! Ready for intake.");
            }
        </script>

    </body>
    </html>
    """
    
    return render_template_string(html_layout, name=developer_name, email=developer_email, p1=developer_phone1, p2=developer_phone2, skills=skills)

if __name__ == "__main__":
    app.run(debug=True)