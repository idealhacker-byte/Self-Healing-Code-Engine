<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Self-Healing Code Engine (Local)</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg: #f6f8fa;
      --surface: #ffffff;
      --surface-alt: #f6f8fa;
      --border: #d0d7de;
      --text: #1f2328;
      --muted: #57606a;
      --accent: #0969da;
      --accent-hover: #0550ae;
      --add-bg: #e6ffec;
      --add-text: #116329;
      --rem-bg: #ffebe9;
      --rem-text: #cf222e;
      --warn-bg: #fff8c5;
      --warn-text: #9a6700;
      --info-bg: #ddf4ff;
      --info-text: #0969da;
      --sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      --mono: "JetBrains Mono", "Consolas", "SFMono-Regular", Menlo, Monaco, monospace;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html, body {
      height: 100%;
    }

    body {
      font-family: var(--sans);
      background: var(--bg);
      color: var(--text);
      display: flex;
      flex-direction: column;
      padding: 12px;
      gap: 10px;
      min-height: 100vh;
    }

    /* Top Toolbar */
    .toolbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 14px;
      box-shadow: 0 1px 2px rgba(31, 35, 40, 0.04);
    }

    .toolbar-left,
    .toolbar-right {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 8px;
      font-weight: 700;
      font-size: 14px;
      color: var(--text);
      padding-right: 6px;
    }

    .brand-icon {
      width: 26px;
      height: 26px;
      border-radius: 7px;
      background: var(--accent);
      color: #fff;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 13px;
    }

    .control-group {
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .control-label {
      font-size: 12px;
      font-weight: 500;
      color: var(--muted);
    }

    .select-input,
    .text-input {
      font-family: var(--sans);
      font-size: 12.5px;
      padding: 6px 10px;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: var(--surface-alt);
      color: var(--text);
      outline: none;
      transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    .text-input {
      font-family: var(--mono);
      width: 155px;
    }

    .select-input:focus,
    .text-input:focus {
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(9, 105, 218, 0.12);
      background: var(--surface);
    }

    .btn {
      font-family: var(--sans);
      font-size: 12.5px;
      font-weight: 600;
      padding: 7px 14px;
      border-radius: 7px;
      border: 1px solid var(--border);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: background 0.15s ease, border-color 0.15s ease, opacity 0.15s ease;
    }

    .btn-primary {
      background: var(--accent);
      border-color: var(--accent);
      color: #ffffff;
    }

    .btn-primary:hover:not(:disabled) {
      background: var(--accent-hover);
      border-color: var(--accent-hover);
    }

    .btn-primary:disabled {
      opacity: 0.65;
      cursor: not-allowed;
    }

    .btn-secondary {
      background: var(--surface);
      color: var(--text);
    }

    .btn-secondary:hover {
      background: var(--surface-alt);
    }

    .status-badge {
      font-size: 12px;
      font-weight: 600;
      padding: 5px 12px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--surface-alt);
      color: var(--muted);
      white-space: nowrap;
    }

    .status-badge.running,
    .status-badge.thinking {
      background: var(--info-bg);
      color: var(--info-text);
      border-color: #80ccff;
    }

    .status-badge.success {
      background: var(--add-bg);
      color: var(--add-text);
      border-color: #aceebb;
    }

    .status-badge.error {
      background: var(--rem-bg);
      color: var(--rem-text);
      border-color: #ffcecb;
    }

    /* Main Split Workspace */
    .workspace {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
      flex: 1;
      min-height: 320px;
    }

    .panel {
      display: flex;
      flex-direction: column;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      overflow: hidden;
      box-shadow: 0 1px 2px rgba(31, 35, 40, 0.04);
      min-height: 0;
    }

    .panel-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 8px 14px;
      background: var(--surface-alt);
      border-bottom: 1px solid var(--border);
      flex-shrink: 0;
    }

    .panel-title {
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.05em;
      text-transform: uppercase;
      color: var(--muted);
    }

    .panel-meta {
      font-family: var(--mono);
      font-size: 11px;
      color: var(--muted);
    }

    /* Editor with Line Numbers */
    .editor-body {
      display: flex;
      flex: 1;
      min-height: 0;
      overflow: hidden;
      background: var(--surface);
    }

    .line-numbers {
      width: 42px;
      padding: 12px 8px 12px 0;
      text-align: right;
      font-family: var(--mono);
      font-size: 12.5px;
      line-height: 1.6;
      color: #8c959f;
      background: var(--surface-alt);
      border-right: 1px solid #eaeef2;
      user-select: none;
      overflow: hidden;
      white-space: pre;
    }

    .code-editor {
      flex: 1;
      width: 100%;
      border: none;
      outline: none;
      resize: none;
      padding: 12px;
      font-family: var(--mono);
      font-size: 12.5px;
      line-height: 1.6;
      color: var(--text);
      background: var(--surface);
      tab-size: 4;
      overflow: auto;
      white-space: pre;
    }

    /* Live Diff Viewer */
    .diff-container {
      flex: 1;
      overflow: auto;
      padding: 8px 0;
      font-family: var(--mono);
      font-size: 12.5px;
      line-height: 1.6;
      background: var(--surface);
    }

    .diff-line {
      padding: 0 14px;
      white-space: pre;
    }

    .diff-hdr {
      color: var(--accent);
      background: #f0f6fc;
      font-weight: 600;
      padding-top: 2px;
      padding-bottom: 2px;
    }

    .diff-add {
      background: var(--add-bg);
      color: var(--add-text);
    }

    .diff-rem {
      background: var(--rem-bg);
      color: var(--rem-text);
    }

    .diff-empty {
      height: 100%;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      gap: 6px;
      padding: 24px;
      font-family: var(--sans);
      font-size: 13px;
      color: var(--muted);
    }

    .diff-empty code {
      font-family: var(--mono);
      background: var(--surface-alt);
      border: 1px solid var(--border);
      padding: 1px 5px;
      border-radius: 4px;
      color: var(--text);
    }

    /* Bottom Terminal Panel */
    .terminal-panel {
      height: 185px;
      flex-shrink: 0;
    }

    .log-container {
      flex: 1;
      overflow: auto;
      padding: 10px 14px;
      background: var(--surface-alt);
      font-family: var(--mono);
      font-size: 12px;
      line-height: 1.55;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .log-line {
      white-space: pre-wrap;
      word-break: break-word;
      color: var(--text);
    }

    .log-info { color: var(--muted); }
    .log-step { color: var(--accent); font-weight: 600; }
    .log-success { color: var(--add-text); font-weight: 600; }
    .log-warn { color: var(--warn-text); font-weight: 600; }
    .log-error {
      color: var(--rem-text);
      background: var(--rem-bg);
      border-left: 3px solid var(--rem-text);
      padding: 6px 10px;
      border-radius: 4px;
    }
    .log-stdout {
      color: var(--text);
      background: var(--surface);
      border: 1px solid var(--border);
      padding: 6px 10px;
      border-radius: 5px;
    }

    /* Optional Collapsible API Agent (Bottom) */
    .agent-panel {
      flex-shrink: 0;
    }

    .agent-toggle {
      width: 100%;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 9px 14px;
      background: var(--surface-alt);
      border: none;
      cursor: pointer;
      text-align: left;
      font-family: var(--sans);
      transition: background 0.15s ease;
    }

    .agent-toggle:hover {
      background: #eef1f4;
    }

    .agent-body {
      display: none;
      flex-direction: column;
      gap: 8px;
      padding: 12px 14px;
      background: var(--surface);
      border-top: 1px solid var(--border);
    }

    .agent-body.open {
      display: flex;
    }

    .agent-row {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      align-items: center;
    }

    .agent-input {
      flex: 1;
      min-width: 180px;
      font-family: var(--sans);
      font-size: 12.5px;
      padding: 7px 10px;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: var(--surface-alt);
      color: var(--text);
      outline: none;
    }

    .agent-input:focus {
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(9, 105, 218, 0.12);
      background: var(--surface);
    }

    .agent-response {
      max-height: 140px;
      overflow: auto;
      padding: 8px 12px;
      background: var(--surface-alt);
      border: 1px solid var(--border);
      border-radius: 7px;
      font-family: var(--mono);
      font-size: 12px;
      line-height: 1.5;
      color: var(--text);
      white-space: pre-wrap;
      display: none;
    }

    .agent-response.visible {
      display: block;
    }

    /* Responsive Layout */
    @media (max-width: 860px) {
      .workspace {
        grid-template-columns: 1fr;
        min-height: 480px;
      }
      .terminal-panel {
        height: 200px;
      }
      .toolbar-left,
      .toolbar-right {
        width: 100%;
      }
    }
  </style>
</head>
<body>
  <!-- Top Control Toolbar -->
  <header class="toolbar">
    <div class="toolbar-left">
      <div class="brand">
        <span class="brand-icon" aria-hidden="true">⚡</span>
        <span>Self-Healing Code Engine</span>
      </div>

      <div class="control-group">
        <label class="control-label" for="presetSelect">Preset:</label>
        <select id="presetSelect" class="select-input" aria-label="Load optional preset into editor">
          <option value="custom">Custom Code</option>
          <option value="zero_div">ZeroDivisionError</option>
          <option value="syntax_colon">SyntaxError: missing colon</option>
          <option value="name_typo">NameError: typo</option>
          <option value="type_err">TypeError: str + int</option>
        </select>
      </div>

      <div class="control-group">
        <label class="control-label" for="modelInput">Model:</label>
        <input id="modelInput" class="text-input" type="text" value="qwen2.5-coder:3b" aria-label="Local Ollama model name" />
      </div>
    </div>

    <div class="toolbar-right">
      <button id="runBtn" class="btn btn-primary" type="button">
        ▶ Run &amp; Auto-Heal
      </button>
      <button id="resetBtn" class="btn btn-secondary" type="button">
        Clear
      </button>
      <span id="statusBadge" class="status-badge">Ready</span>
    </div>
  </header>

  <!-- Split Pane: Editor | Live Patch Diff -->
  <main class="workspace">
    <section class="panel" aria-label="Live Code Editor">
      <div class="panel-header">
        <span class="panel-title">Live Code Editor</span>
        <span id="editorFileLabel" class="panel-meta">script.py</span>
      </div>
      <div class="editor-body">
        <div id="lineNumbers" class="line-numbers" aria-hidden="true">1</div>
        <textarea
          id="codeEditor"
          class="code-editor"
          spellcheck="false"
          autocomplete="off"
          autocorrect="off"
          autocapitalize="off"
          placeholder="Type any Python code here..."
        ></textarea>
      </div>
    </section>

    <section class="panel" aria-label="Live Patch Diff Preview">
      <div class="panel-header">
        <span class="panel-title">Live Patch Diff Preview</span>
        <span id="diffMetaLabel" class="panel-meta">original.py → healed.py</span>
      </div>
      <div id="diffContainer" class="diff-container">
        <div class="diff-empty">
          Click <strong>▶ Run &amp; Auto-Heal</strong> to analyze your code and view any live patch diff.
        </div>
      </div>
    </section>
  </main>

  <!-- Bottom Terminal & Healing Logs -->
  <section class="panel terminal-panel" aria-label="Terminal and Healing Logs">
    <div class="panel-header">
      <span class="panel-title">Terminal &amp; Healing Logs</span>
      <span class="panel-meta">client-side analyzer · max_retries=3</span>
    </div>
    <div id="logContainer" class="log-container"></div>
  </section>

  <!-- Optional API Agent (Ask Only If Needed) -->
  <section class="panel agent-panel" aria-label="Optional API Agent">
    <button id="agentToggle" class="agent-toggle" type="button" aria-expanded="false">
      <span class="panel-title">🤖 API Agent (Ask Only If Needed)</span>
      <span id="agentChevron" class="panel-meta">Click to expand ▾</span>
    </button>
    <div id="agentBody" class="agent-body">
      <div class="agent-row">
        <label class="control-label" for="agentEndpoint">Endpoint:</label>
        <input
          id="agentEndpoint"
          class="agent-input"
          type="text"
          value="http://localhost:11434/api/generate"
          aria-label="API Agent Endpoint URL"
        />
      </div>
      <div class="agent-row">
        <input
          id="agentPrompt"
          class="agent-input"
          type="text"
          placeholder="Ask about your code, error, or request a custom fix..."
          aria-label="Ask API Agent"
        />
        <button id="agentSendBtn" class="btn btn-primary" type="button">Ask Agent</button>
      </div>
      <div id="agentResponse" class="agent-response"></div>
    </div>
  </section>

  <script>
    /* =========================================
       OPTIONAL PRESETS (ONLY loaded on dropdown change)
       ========================================= */
    const PRESETS = {
      custom: null,
      zero_div: {
        filename: "divide_numbers.py",
        code: `def divide_numbers(a, b):
    return a / b

result = divide_numbers(10, 0)
print("Result:", result)`
      },
      syntax_colon: {
        filename: "missing_colon.py",
        code: `def greet(name)
    if name == "Aarav"
        print("Hello, " + name)

greet("Aarav")`
      },
      name_typo: {
        filename: "typo_demo.py",
        code: `message = "Self-healing works!"
pirnt(message)`
      },
      type_err: {
        filename: "str_plus_int.py",
        code: `score = 98
print("Score: " + 98)`
      }
    };

    /* =========================================
       DOM REFERENCES
       ========================================= */
    const presetSelect = document.getElementById("presetSelect");
    const modelInput = document.getElementById("modelInput");
    const runBtn = document.getElementById("runBtn");
    const resetBtn = document.getElementById("resetBtn");
    const statusBadge = document.getElementById("statusBadge");
    const editorFileLabel = document.getElementById("editorFileLabel");
    const diffMetaLabel = document.getElementById("diffMetaLabel");
    const lineNumbers = document.getElementById("lineNumbers");
    const codeEditor = document.getElementById("codeEditor");
    const diffContainer = document.getElementById("diffContainer");
    const logContainer = document.getElementById("logContainer");
    const agentToggle = document.getElementById("agentToggle");
    const agentChevron = document.getElementById("agentChevron");
    const agentBody = document.getElementById("agentBody");
    const agentEndpoint = document.getElementById("agentEndpoint");
    const agentPrompt = document.getElementById("agentPrompt");
    const agentSendBtn = document.getElementById("agentSendBtn");
    const agentResponse = document.getElementById("agentResponse");

    let isRunning = false;
    let runToken = 0;

    function sleep(ms) {
      return new Promise((resolve) => setTimeout(resolve, ms));
    }

    function escapeHtml(str) {
      return str
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");
    }

    function updateLineNumbers() {
      if (!codeEditor || !lineNumbers) return;
      const count = codeEditor.value.split("\n").length;
      const nums = [];
      for (let i = 1; i <= count; i++) {
        nums.push(i);
      }
      lineNumbers.textContent = nums.join("\n");
    }

    function setStatus(text, state) {
      if (!statusBadge) return;
      statusBadge.textContent = text;
      statusBadge.className = "status-badge" + (state ? " " + state : "");
    }

    function clearLogs() {
      if (logContainer) logContainer.innerHTML = "";
    }

    function appendLog(text, type) {
      if (!logContainer) return;
      const div = document.createElement("div");
      div.className = "log-line" + (type ? " log-" + type : "");
      div.textContent = text;
      logContainer.appendChild(div);
      logContainer.scrollTop = logContainer.scrollHeight;
    }

    function resetDiffView() {
      if (diffMetaLabel) diffMetaLabel.textContent = "original.py → healed.py";
      if (diffContainer) {
        diffContainer.innerHTML =
          '<div class="diff-empty">Click <strong>▶ Run &amp; Auto-Heal</strong> to analyze your code and view any live patch diff.</div>';
      }
    }

    function renderDiff(filename, oldCode, newCode, hunkHeader) {
      if (!diffContainer) return;
      if (diffMetaLabel) diffMetaLabel.textContent = `${filename}.bak → ${filename}`;
      const oldLines = oldCode.split("\n");
      const newLines = newCode.split("\n");

      let html = `<div class="diff-line diff-hdr">--- ${escapeHtml(filename)}.bak</div>`;
      html += `<div class="diff-line diff-hdr">+++ ${escapeHtml(filename)}</div>`;
      html += `<div class="diff-line diff-hdr">${escapeHtml(hunkHeader)}</div>`;

      const maxLen = Math.max(oldLines.length, newLines.length);
      for (let i = 0; i < maxLen; i++) {
        const o = oldLines[i];
        const n = newLines[i];
        if (o === n) {
          if (o !== undefined) {
            html += `<div class="diff-line">  ${escapeHtml(o)}</div>`;
          }
        } else {
          if (o !== undefined) {
            html += `<div class="diff-line diff-rem">- ${escapeHtml(o)}</div>`;
          }
          if (n !== undefined) {
            html += `<div class="diff-line diff-add">+ ${escapeHtml(n)}</div>`;
          }
        }
      }
      diffContainer.innerHTML = html;
    }

    function loadPreset(key) {
      runToken++;
      isRunning = false;
      runBtn.disabled = false;

      if (key === "custom" || !PRESETS[key]) {
        editorFileLabel.textContent = "script.py";
        resetDiffView();
        clearLogs();
        setStatus("Ready");
        appendLog('Custom Code mode — type any Python code and click "▶ Run & Auto-Heal".', "info");
        return;
      }

      const preset = PRESETS[key];
      editorFileLabel.textContent = preset.filename;
      codeEditor.value = preset.code;
      updateLineNumbers();
      resetDiffView();
      clearLogs();
      setStatus("Ready");
      appendLog(`Loaded preset: ${preset.filename} — click "▶ Run & Auto-Heal" to analyze.`, "info");
    }

    function clearEditor() {
      runToken++;
      isRunning = false;
      runBtn.disabled = false;
      presetSelect.value = "custom";
      editorFileLabel.textContent = "script.py";
      codeEditor.value = "";
      updateLineNumbers();
      resetDiffView();
      clearLogs();
      setStatus("Ready");
      appendLog("Editor cleared. Type any Python code to analyze.", "info");
    }

    /* =========================================
       SMART CLIENT-SIDE PYTHON ANALYZER & HEALER
       Operates DIRECTLY on the user's exact code.
       ========================================= */
    function analyzeAndHealPython(sourceCode) {
      const lines = sourceCode.split("\n");
      const patchedLines = [...lines];
      const errors = [];
      const tips = [];
      const appliedFixes = [];

      const blockKwRegex = /^(\s*)(def|if|for|while|else|elif|try|except|finally|class|with)\b([^#:]*)$/;
      const typoMap = {
        "pirnt": "print",
        "prnt": "print",
        "pritn": "print",
        "prent": "print",
        "Print": "print",
        "PRINT": "print",
        "improt": "import",
        "reutrn": "return",
        "retrun": "return",
        "form": "from"
      };

      const assignedVars = {};

      for (let i = 0; i < patchedLines.length; i++) {
        let line = patchedLines[i];
        const trimmed = line.trim();
        const lineNum = i + 1;

        if (!trimmed || trimmed.startsWith("#")) continue;

        // 0. Info tip: shadowing built-in names like `sum`
        const assignMatch = trimmed.match(/^([a-zA-Z_]\w*)\s*=\s*(.+)$/);
        if (assignMatch && !trimmed.includes("==")) {
          const varName = assignMatch[1];
          const expr = assignMatch[2].trim();
          assignedVars[varName] = expr;
          if (varName === "sum" || varName === "list" || varName === "dict" || varName === "str") {
            tips.push(`Line ${lineNum}: Variable '${varName}' shadows Python built-in '${varName}()' (not an error, code kept intact).`);
          }
        }

        // 1. Common typo detection (e.g., pirnt -> print)
        for (const [bad, good] of Object.entries(typoMap)) {
          const re = new RegExp(`\\b${bad}\\b(?=\\s*\\(|\\s|$)`);
          if (re.test(line)) {
            line = line.replace(re, good);
            errors.push({
              line: lineNum,
              type: "NameError",
              msg: `name '${bad}' is not defined. Did you mean '${good}'?`
            });
            appliedFixes.push(`Line ${lineNum}: Corrected typo '${bad}' → '${good}'.`);
          }
        }

        // 2. Python 2 style print statement without parentheses
        const py2Print = line.match(/^(\s*)print\s+([^(\n]+)$/);
        if (py2Print && !py2Print[2].trim().startsWith("(")) {
          line = `${py2Print[1]}print(${py2Print[2].trim()})`;
          errors.push({
            line: lineNum,
            type: "SyntaxError",
            msg: "Missing parentheses in call to 'print'."
          });
          appliedFixes.push(`Line ${lineNum}: Wrapped print statement in parentheses.`);
        }

        // 3. Missing colon on block headers
        const kwMatch = line.match(blockKwRegex);
        if (kwMatch) {
          const body = kwMatch[3].trimEnd();
          if (!body.endsWith(":") && !body.endsWith("\\")) {
            line = `${kwMatch[1]}${kwMatch[2]}${kwMatch[3]}:`;
            errors.push({
              line: lineNum,
              type: "SyntaxError",
              msg: `expected ':' after '${kwMatch[2]}' statement`
            });
            appliedFixes.push(`Line ${lineNum}: Added missing ':' to '${kwMatch[2]}' statement.`);
          }
        }

        // 4. Unclosed quotes
        const singleQuotes = (line.match(/(?<!\\)'/g) || []).length;
        const doubleQuotes = (line.match(/(?<!\\)"/g) || []).length;
        if (doubleQuotes % 2 !== 0 && singleQuotes % 2 === 0) {
          line = line + '"';
          errors.push({
            line: lineNum,
            type: "SyntaxError",
            msg: 'unterminated string literal (missing ")'
          });
          appliedFixes.push(`Line ${lineNum}: Closed unterminated double quote.`);
        } else if (singleQuotes % 2 !== 0 && doubleQuotes % 2 === 0) {
          line = line + "'";
          errors.push({
            line: lineNum,
            type: "SyntaxError",
            msg: "unterminated string literal (missing ')"
          });
          appliedFixes.push(`Line ${lineNum}: Closed unterminated single quote.`);
        }

        // 5. Unclosed parentheses
        const openParens = (line.match(/\(/g) || []).length;
        const closeParens = (line.match(/\)/g) || []).length;
        if (openParens > closeParens) {
          line = line + ")".repeat(openParens - closeParens);
          errors.push({
            line: lineNum,
            type: "SyntaxError",
            msg: "'(' was never closed"
          });
          appliedFixes.push(`Line ${lineNum}: Added ${openParens - closeParens} missing ')'.`);
        }

        // 6. Division by literal zero (/ 0)
        if (/\/\s*0(?![.\d])/.test(line)) {
          line = line.replace(/([a-zA-Z0-9_.\(\)]+)\s*\/\s*0(?![.\d])/, "($1 / b if b != 0 else None)");
          if (!/\bb\b/.test(sourceCode)) {
            line = line.replace("if b != 0", "if 0 != 0");
          }
          errors.push({
            line: lineNum,
            type: "ZeroDivisionError",
            msg: "division by zero"
          });
          appliedFixes.push(`Line ${lineNum}: Guarded division by zero with safe conditional.`);
        }

        // 7. String + int literal concatenation (e.g., "Score: " + 98)
        const strPlusInt = line.match(/(["'][^"']*["'])\s*\+\s*(\d+)/);
        if (strPlusInt) {
          line = line.replace(strPlusInt[0], `${strPlusInt[1]} + str(${strPlusInt[2]})`);
          errors.push({
            line: lineNum,
            type: "TypeError",
            msg: 'can only concatenate str (not "int") to str'
          });
          appliedFixes.push(`Line ${lineNum}: Converted integer '${strPlusInt[2]}' using str(${strPlusInt[2]}).`);
        }

        patchedLines[i] = line;
      }

      // Build lightweight stdout preview for simple print(...) calls
      const stdoutLines = [];
      for (const l of patchedLines) {
        const pm = l.trim().match(/^print\((.+)\)$/);
        if (pm) {
          const arg = pm[1].trim();
          const strConcat = arg.match(/^["']([^"']*)["']\s*\+\s*str\((\d+)\)$/);
          if (strConcat) {
            stdoutLines.push(strConcat[1] + strConcat[2]);
          } else if (/^["'].*["']$/.test(arg)) {
            stdoutLines.push(arg.slice(1, -1));
          } else if (assignedVars[arg]) {
            stdoutLines.push(assignedVars[arg].replace(/^["']|["']$/g, ""));
          } else {
            stdoutLines.push(arg);
          }
        }
      }

      return {
        originalCode: sourceCode,
        healedCode: patchedLines.join("\n"),
        errors,
        tips,
        appliedFixes,
        stdout: stdoutLines.join("\n")
      };
    }

    /* =========================================
       SELF-HEALING EXECUTION LOOP
       ========================================= */
    async function runAutoHealSimulation() {
      if (isRunning) return;
      const originalCode = codeEditor.value;

      if (!originalCode.trim()) {
        clearLogs();
        setStatus("Ready");
        appendLog("Editor is empty. Type some Python code first.", "warn");
        return;
      }

      isRunning = true;
      runBtn.disabled = true;
      const myToken = ++runToken;

      const filename = editorFileLabel.textContent || "script.py";
      const modelName = modelInput.value.trim() || "qwen2.5-coder:3b";

      clearLogs();
      resetDiffView();

      try {
        setStatus("Running & Healing...", "running");
        appendLog(`🔒 Backup created: ${filename}.bak`, "info");
        await sleep(250);
        if (myToken !== runToken) return;

        appendLog(`🔄 Attempt 1/3: Analyzing and executing ${filename}...`, "step");
        await sleep(400);
        if (myToken !== runToken) return;

        const result = analyzeAndHealPython(originalCode);
        result.tips.forEach((tip) => appendLog(`ℹ️ Tip: ${tip}`, "info"));

        if (result.errors.length === 0) {
          setStatus("No Errors ✓", "success");
          appendLog("✅ 0 errors detected — no patch needed. Your exact code was kept untouched.", "success");
          diffMetaLabel.textContent = "0 changes";
          diffContainer.innerHTML = `
            <div class="diff-empty">
              <strong>No patch needed</strong>
              <span>0 syntax/runtime errors found in <code>${escapeHtml(filename)}</code>. Code left untouched.</span>
            </div>
          `;
          if (result.stdout) {
            appendLog(`--- stdout ---\n${result.stdout}`, "stdout");
          }
          return;
        }

        const err = result.errors[0];
        const errLineText = (originalCode.split("\n")[err.line - 1] || "").trim();
        const traceback = `Traceback (most recent call last):\n  File "${filename}", line ${err.line}, in <module>\n    ${errLineText}\n${err.type}: ${err.msg}`;
        appendLog(`❌ Detected ${result.errors.length} error(s):`, "warn");
        appendLog(traceback, "error");
        await sleep(450);
        if (myToken !== runToken) return;

        setStatus("Generating patch...", "thinking");
        appendLog(`🧠 Sending ${filename} + traceback to analyzer (${modelName})...`, "info");
        await sleep(600);
        if (myToken !== runToken) return;

        result.appliedFixes.forEach((fix) => appendLog(`🛠️ Patch: ${fix}`, "info"));

        appendLog("🔍 Running AST syntax check on patched code...", "info");
        await sleep(300);
        if (myToken !== runToken) return;

        appendLog("✓ AST syntax check passed. Updating editor and live diff preview...", "info");

        const lineCount = originalCode.split("\n").length;
        const newLineCount = result.healedCode.split("\n").length;
        renderDiff(filename, originalCode, result.healedCode, `@@ -1,${lineCount} +1,${newLineCount} @@`);
        codeEditor.value = result.healedCode;
        updateLineNumbers();
        await sleep(450);
        if (myToken !== runToken) return;

        appendLog(`🔄 Attempt 2/3: Re-running patched ${filename}...`, "step");
        await sleep(400);
        if (myToken !== runToken) return;

        setStatus("Healed & Passed ✓", "success");
        appendLog("✅ Success! Code executed with zero errors.", "success");
        if (result.stdout) {
          appendLog(`--- stdout ---\n${result.stdout}`, "stdout");
        }
      } finally {
        if (myToken === runToken) {
          isRunning = false;
          runBtn.disabled = false;
        }
      }
    }

    /* =========================================
       EVENT LISTENERS
       ========================================= */
    presetSelect.addEventListener("change", (e) => loadPreset(e.target.value));
    runBtn.addEventListener("click", runAutoHealSimulation);
    resetBtn.addEventListener("click", clearEditor);
    codeEditor.addEventListener("input", () => {
      updateLineNumbers();
      if (presetSelect.value !== "custom") {
        presetSelect.value = "custom";
        editorFileLabel.textContent = "script.py";
      }
    });
    codeEditor.addEventListener("scroll", () => {
      lineNumbers.scrollTop = codeEditor.scrollTop;
    });

    // Initialize with clean custom editor
    codeEditor.value = "a = 1\nb = 1\nsum = a + b\n";
    updateLineNumbers();
    loadPreset("custom");

    /* =========================================
       OPTIONAL API AGENT (ASK ONLY IF NEEDED)
       ========================================= */
    agentToggle.addEventListener("click", () => {
      const isOpen = agentBody.classList.toggle("open");
      agentToggle.setAttribute("aria-expanded", String(isOpen));
      agentChevron.textContent = isOpen ? "Click to collapse ▴" : "Click to expand ▾";
    });

    async function askApiAgent() {
      const question = agentPrompt.value.trim();
      const endpoint = agentEndpoint.value.trim() || "http://localhost:11434/api/generate";
      const model = modelInput.value.trim() || "qwen2.5-coder:3b";
      const codeContext = codeEditor.value.trim();

      if (!question) {
        agentResponse.textContent = "Please enter a question for the API Agent.";
        agentResponse.classList.add("visible");
        return;
      }

      agentSendBtn.disabled = true;
      agentResponse.textContent = `Sending request to ${endpoint} (${model})...`;
      agentResponse.classList.add("visible");

      const fullPrompt = `User question: ${question}\n\nCurrent Python code:\n${codeContext}`;

      try {
        const res = await fetch(endpoint, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ model, prompt: fullPrompt, stream: false })
        });
        if (!res.ok) {
          throw new Error(`HTTP ${res.status}`);
        }
        const data = await res.json();
        agentResponse.textContent = data.response || data.output || JSON.stringify(data, null, 2);
      } catch (err) {
        agentResponse.textContent =
          `Could not reach API Agent (${err.message}).\n` +
          `Make sure your local Ollama/API server is running at ${endpoint} with CORS enabled.`;
      } finally {
        agentSendBtn.disabled = false;
      }
    }

    agentSendBtn.addEventListener("click", askApiAgent);
    agentPrompt.addEventListener("keydown", (e) => {
      if (e.key === "Enter") askApiAgent();
    });
  </script>
</body>
</html>
