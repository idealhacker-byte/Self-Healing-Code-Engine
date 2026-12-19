import ast 
import difflib 
import os
import re 
import subprocess 
import tempfile import requests from flask
import Flask, jsonify, render_template, request
app = Flask(name)
OLLAMA_URL = "http://localhost:11434/api/generate" 
DEFAULT_MODEL = "qwen2.5-coder:3b"
MAX_RETRIES = 3
def run_python_code(code_str): with tempfile.
NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8") as tmp: tmp.write(code_str) tmp_path = tmp.name
try:
    proc = subprocess.run(
        ["python", tmp_path],
        capture_output=True,
        text=True,
        timeout=15
    )
    return proc.returncode, proc.stdout, proc.stderr
except subprocess.TimeoutExpired:
    return -1, "", "TimeoutError: Code took longer than 15 seconds."
finally:
    if os.path.exists(tmp_path):
        os.remove(tmp_path)

def ask_ollama_for_fix(code_str, error_log, model_name):
prompt = (
"You are a self-healing code engine.\n"
"Fix the bug in the following Python code based on the error traceback.\n"
"Return ONLY the complete, corrected Python code inside a python ...  block.\n\n"
f"### Broken Code:\npython\n{code_str}\n\n\n"
f"### Error Traceback:\ntext\n{error_log}\n\n"
)
res = requests.post(
OLLAMA_URL,
json={"model": model_name, "prompt": prompt, "stream": False},
timeout=90
)
res.raise_for_status()
raw = res.json().get("response", "")
match = re.search(r"python\s*(.*?)\s*", raw, re.DOTALL)
return (match.group(1) if match else raw).strip()

def build_diff(old_code, new_code):
return list(difflib.unified_diff(
old_code.splitlines(),
new_code.splitlines(),
fromfile="original.py",
tofile="healed.py",
lineterm=""
))

@app.route("/")
def index():
return render_template("index.html")
@app.route("/heal", methods=["POST"])
def heal():
data = request.get_json(force=True)
original_code = data.get("code", "")
model_name = (data.get("model") or DEFAULT_MODEL).strip()
if not original_code.strip():
    return jsonify({"status": "error", "logs": ["Code editor is empty."]}), 400

current_code = original_code
logs = []
final_status = "failed"
stdout_output = ""

for attempt in range(1, MAX_RETRIES + 1):
    logs.append(f"Attempt {attempt}/{MAX_RETRIES}: Executing Python code...")
    returncode, stdout, stderr = run_python_code(current_code)

    if returncode == 0:
        logs.append("Success! Code executed with zero errors.")
        stdout_output = stdout.strip()
        final_status = "passed"
        break
      
    logs.append(f"Error detected:\n{stderr.strip()}")

    if attempt == MAX_RETRIES:
        logs.append("Max retries reached. Could not fully heal code.")
        break

    logs.append(f"Asking local Ollama ({model_name}) for a fix...")
    try:
        fixed_code = ask_ollama_for_fix(current_code, stderr, model_name)
    except Exception as e:
        logs.append(f"Ollama connection error: {e}")
        final_status = "ollama_error"
        break
    try:
        ast.parse(fixed_code)
        logs.append("AST syntax check passed.")
    except SyntaxError as se:
        logs.append(f"LLM returned invalid syntax ({se}). Retrying...")
        continue
    current_code = fixed_code
    logs.append("Patch applied. Re-testing...")

diff_lines = build_diff(original_code, current_code)

return jsonify({
    "status": final_status,
    "healed_code": current_code,
    "diff": diff_lines,
    "stdout": stdout_output,
    "logs": logs
})
if name == "main":
app.run(debug=True, port=5000)
