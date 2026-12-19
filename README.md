⚡ Self-Healing Code Engine (Local)

A lightweight, clean Self-Healing Code Engine with a split-pane code editor, live patch diff preview, terminal logs, and an optional collapsible API Agent powered by local Ollama (or any custom LLM endpoint).

Live Preview: Open the deployed GitHub Pages link for this repository to try the client-side browser analyzer & live diff preview immediately—no installation required!

✨ Features

Live Code Editor & Diff Preview: Write Python code on the left and inspect unified line-by-line diffs (- removed / + added) on the right.

Self-Healing Loop: Captures errors, generates patches, runs an AST syntax check (ast.parse), and re-tests automatically.

Client-Side Preview Mode (index.html): Works directly on GitHub Pages for quick syntax, typo (Print/pirnt), ZeroDivisionError, and TypeError checks.

Real Local Backend (app.py): Runs any custom Python script via subprocess and heals real tracebacks using your local Ollama model (qwen2.5-coder:3b or 7b).

Optional API Agent: Collapsible bottom panel to ask questions about your code only when needed.
📁 Project Structure

self-healing-code-engine/

├── index.html          # Rename self_healing_engine.html -> index.html (for GitHub Pages live preview)

├── app.py              # Optional Flask + Ollama backend for real Python execution

├── templates/
│   └── index.html      # Copy of index.html when running via Flask

├── requirements.txt    # Python dependencies for backend mode

├── .gitignore

└── README.md

🚀 Run Locally (Real Backend Mode)

Install dependencies:

pip install -r requirements.txt

Pull a local coding model in Ollama:

ollama pull qwen2.5-coder:3b

Start the Flask server:

python app.py

Open http://127.0.0.1:5000 in your browser.

🌐 Enable Live Preview on GitHub Pages

Push all files to your GitHub repository (make sure self_healing_engine.html is saved as index.html in the root folder).

Go to Settings → Pages.

Under Build and deployment, select Deploy from a branch.

Choose main branch and / (root) folder, then click Save.

After 1–2 minutes, GitHub will give you a live URL: https://idealhacker-byte.github.io/Self-Healing-Code-Engine/

