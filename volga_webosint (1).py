import os
import sys
import time
import requests
from flask import Flask, request, jsonify, render_template_string
import urllib3

# SSL Warning ignore
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

# ============================================
# API CONFIGURATION
# ============================================
API_KEY = 'ANISH-EXPLOITS'
API_URL = 'https://vectraenexploits.onlinee.bond/osint/api.php'

# ============================================
# HTML FRONTEND (Cyber Hacker Theme)
# ============================================
HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>VOLGA OSINT - INTELLIGENCE</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Rajdhani:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Rajdhani', sans-serif;
            background: #050505;
            color: #00ff41;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            overflow-x: hidden;
            background-image: 
                linear-gradient(rgba(0, 255, 65, 0.03) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0, 255, 65, 0.03) 1px, transparent 1px);
            background-size: 30px 30px;
        }
        
        /* Disclaimer */
        .disclaimer-overlay {
            position: fixed; top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(0,0,0,0.95); z-index: 9999;
            display: flex; justify-content: center; align-items: center; backdrop-filter: blur(5px);
        }
        .disclaimer-overlay.hidden { display: none !important; }
        .disclaimer-box {
            background: #000; border: 1px solid #00ff41;
            border-radius: 8px; padding: 40px 30px; max-width: 480px; width: 90%;
            text-align: center; box-shadow: 0 0 30px rgba(0,255,65,0.2);
            position: relative; font-family: 'Share Tech Mono', monospace;
        }
        .disclaimer-box::before {
            content: ''; position: absolute; top: 0; left: 0; width: 100%; height: 2px;
            background: #00ff41; box-shadow: 0 0 10px #00ff41;
        }
        .disclaimer-box h2 { font-size: 22px; margin-bottom: 15px; text-shadow: 0 0 10px #00ff41; }
        .disclaimer-box .content { color: #888; font-size: 13px; line-height: 1.8; margin-bottom: 25px; }
        .disclaimer-box .btn-accept {
            padding: 12px 30px; background: transparent; border: 1px solid #00ff41;
            color: #00ff41; font-family: 'Share Tech Mono', monospace; font-size: 14px; 
            cursor: pointer; transition: 0.3s; text-transform: uppercase; letter-spacing: 2px;
        }
        .disclaimer-box .btn-accept:hover { background: #00ff41; color: #000; box-shadow: 0 0 20px rgba(0,255,65,0.5); }

        /* Main Container */
        .main-container { max-width: 600px; width: 100%; padding: 30px 20px; margin-top: 50px; z-index: 10; }

        /* Header */
        .header { text-align: center; margin-bottom: 40px; }
        .header h1 { 
            font-family: 'Share Tech Mono', monospace; font-size: 32px; 
            letter-spacing: 4px; text-transform: uppercase; margin-bottom: 10px;
            text-shadow: 0 0 15px rgba(0,255,65,0.6);
        }
        .header .subtitle { font-size: 12px; color: #666; letter-spacing: 2px; text-transform: uppercase; }
        .header .status { 
            display: inline-block; margin-top: 15px; font-size: 11px; 
            padding: 5px 15px; border: 1px solid rgba(0,255,65,0.3); border-radius: 20px;
            color: #00ff41; letter-spacing: 1px; animation: pulse 2s infinite;
        }
        @keyframes pulse { 0%, 100% { opacity: 0.7; } 50% { opacity: 1; text-shadow: 0 0 10px #00ff41; } }

        /* Card */
        .card {
            background: rgba(0, 0, 0, 0.8); border: 1px solid rgba(0, 255, 65, 0.2);
            border-radius: 10px; overflow: hidden; backdrop-filter: blur(10px);
            box-shadow: 0 0 20px rgba(0,0,0,0.8);
        }
        .card-header {
            background: rgba(0, 255, 65, 0.05); padding: 20px; text-align: center;
            border-bottom: 1px solid rgba(0, 255, 65, 0.2);
        }
        .card-header h2 { font-size: 18px; letter-spacing: 2px; color: #00ff41; }
        .card-body { padding: 30px; }

        /* Inputs */
        .form-group { margin-bottom: 20px; }
        .form-label { display: block; font-size: 11px; color: #888; margin-bottom: 8px; letter-spacing: 1px; }
        .input-group { 
            display: flex; 
            background: #000; 
            border: 1px solid #333; 
            border-radius: 5px; 
            transition: 0.3s; 
            width: 100%;
            overflow: hidden;
        }
        .input-group:focus-within { border-color: #00ff41; box-shadow: 0 0 15px rgba(0,255,65,0.2); }
        .input-group .prefix { 
            padding: 15px; color: #00ff41; border-right: 1px solid #333; 
            font-family: 'Share Tech Mono', monospace; font-size: 16px; 
            flex-shrink: 0;
            display: flex;
            align-items: center;
        }
        .input-group input { 
            flex: 1; 
            min-width: 0; 
            background: transparent; 
            border: none; 
            color: #fff; 
            padding: 15px; 
            font-family: 'Share Tech Mono', monospace; 
            font-size: 16px; 
            outline: none; 
            letter-spacing: 1px;
        }
        .input-group input::placeholder {
            font-size: 14px;
            letter-spacing: 0.5px;
        }

        /* Button */
        .btn-search {
            width: 100%; padding: 15px; background: transparent; border: 1px solid #00ff41;
            color: #00ff41; font-family: 'Share Tech Mono', monospace; font-size: 16px;
            cursor: pointer; transition: 0.3s; text-transform: uppercase; letter-spacing: 2px;
            display: flex; justify-content: center; align-items: center; gap: 10px;
        }
        .btn-search:hover:not(:disabled) { background: #00ff41; color: #000; box-shadow: 0 0 20px rgba(0,255,65,0.4); }
        .btn-search:disabled { opacity: 0.5; cursor: not-allowed; }

        /* Results */
        .result-box { margin-top: 25px; display: none; border: 1px solid rgba(0,255,65,0.3); border-radius: 5px; }
        .result-box.show { display: block; animation: fadeIn 0.5s ease; }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
        .result-header {
            background: rgba(0,255,65,0.1); padding: 10px 15px; display: flex;
            justify-content: space-between; font-size: 11px; border-bottom: 1px solid rgba(0,255,65,0.2);
        }
        .result-item {
            display: flex; padding: 12px 15px; border-bottom: 1px solid rgba(255,255,255,0.05);
            font-family: 'Share Tech Mono', monospace; font-size: 13px;
            flex-wrap: wrap;
        }
        .result-item:last-child { border-bottom: none; }
        .result-item .label { color: #666; width: 40%; text-transform: uppercase; }
        .result-item .value { color: #fff; width: 60%; text-align: right; word-break: break-word; }
        .result-item .value.highlight { color: #00ff41; text-shadow: 0 0 5px rgba(0,255,65,0.5); }

        /* Footer & Social Buttons */
        .footer { text-align: center; margin-top: 40px; display: flex; flex-direction: column; align-items: center; gap: 12px; }
        .footer .dev-text { font-size: 11px; color: #444; letter-spacing: 1px; }
        .footer .dev-text span { color: #00ff41; font-weight: bold; }
        
        .social-btn {
            display: flex; align-items: center; justify-content: center; gap: 8px;
            width: 100%; max-width: 250px; padding: 12px; background: rgba(0,255,65,0.05);
            border: 1px solid rgba(0,255,65,0.2); border-radius: 5px; color: #00ff41;
            font-family: 'Share Tech Mono', monospace; font-size: 14px; text-decoration: none;
            transition: 0.3s;
        }
        .social-btn:hover { background: rgba(0,255,65,0.15); border-color: #00ff41; box-shadow: 0 0 15px rgba(0,255,65,0.2); }
        .social-btn i { font-size: 16px; }

        /* Mobile Fixes */
        @media (max-width: 480px) {
            .main-container { padding: 20px 15px; }
            .card-body { padding: 20px; }
            .input-group .prefix { padding: 12px 10px; font-size: 14px; }
            .input-group input { padding: 12px 10px; font-size: 15px; letter-spacing: 0.5px; }
            .input-group input::placeholder { font-size: 12px; }
            .result-item .label { width: 100%; margin-bottom: 5px; }
            .result-item .value { width: 100%; text-align: left; }
        }
    </style>
</head>
<body>

<div class="disclaimer-overlay" id="disclaimerOverlay">
    <div class="disclaimer-box">
        <h2>[ WARNING ]</h2>
        <div class="content">
            This tool is for educational and security awareness purposes only.<br>
            All data is obtained from publicly available sources.<br><br>
            System use is monitored.
        </div>
        <button class="btn-accept" onclick="acceptDisclaimer()">I UNDERSTAND</button>
    </div>
</div>

<div class="main-container">
    <div class="header">
        <h1>VOLGA OSINT</h1>
        <div class="subtitle">Intelligence & Cyber Research</div>
        <div class="status"><i class="fas fa-circle" style="font-size:8px; margin-right:5px;"></i> SYSTEM ONLINE</div>
    </div>

    <div class="card">
        <div class="card-header">
            <h2>PHONE NUMBER LOOKUP</h2>
        </div>
        <div class="card-body">
            <div class="form-group">
                <label class="form-label">TARGET NUMBER</label>
                <div class="input-group">
                    <span class="prefix">+91</span>
                    <input type="tel" id="serviceInput" placeholder="Enter 10-digit number" maxlength="10" inputmode="numeric">
                </div>
            </div>

            <button class="btn-search" id="trackBtn" onclick="searchNow()">
                <i class="fas fa-search"></i> EXECUTE QUERY
            </button>

            <div class="result-box" id="resultBox">
                <div class="result-header">
                    <span>[ DATA RETRIEVED ]</span>
                    <span><span id="recordCount">0</span> RECORDS</span>
                </div>
                <div id="resultContent"></div>
            </div>
            
            <div id="errorText" style="color:#ff3333; font-size:12px; margin-top:15px; text-align:center; display:none; font-family:'Share Tech Mono', monospace;"></div>
        </div>
    </div>

    <div class="footer">
        <div class="dev-text">DEVELOPED BY <span>@VolgaStocks</span></div>
        
        <a href="https://t.me/VolgaStocks" target="_blank" class="social-btn">
            <i class="fab fa-telegram-plane"></i> CONTACT OWNER
        </a>
        
        <a href="https://t.me/+NMkWZIXFtrszMzI9" target="_blank" class="social-btn">
            <i class="fab fa-telegram"></i> UPDATE CHANNEL
        </a>
    </div>
</div>

<script>
function acceptDisclaimer() {
    document.getElementById('disclaimerOverlay').classList.add('hidden');
}

async function callAPI(query) {
    try {
        const response = await fetch(`/api/search?query=${encodeURIComponent(query)}`);
        return await response.json();
    } catch (error) {
        return { status: 'error', message: 'Connection failed' };
    }
}

function displayResults(data) {
    const resultBox = document.getElementById('resultBox');
    const resultContent = document.getElementById('resultContent');
    const errorText = document.getElementById('errorText');

    if (data.error || (data.status && data.status === 'error')) {
        resultBox.classList.remove('show');
        errorText.textContent = 'ERROR: ' + (data.message || data.error || 'Unknown error');
        errorText.style.display = 'block';
        return;
    }

    let records = data.data || (Array.isArray(data) ? data : [data]);
    records = records.filter(item => item && Object.keys(item).length > 0);

    if (records.length > 0) {
        document.getElementById('recordCount').textContent = records.length;
        let html = '';
        const info = records[0]; // Show first record

        const fields = [
            { keys: ['name', 'full_name'], label: 'NAME' },
            { keys: ['fname', 'father_name'], label: 'FATHER' },
            { keys: ['num', 'phone', 'mobile'], label: 'PHONE' },
            { keys: ['circle', 'operator'], label: 'CIRCLE' },
            { keys: ['aadhar', 'aadhaar'], label: 'AADHAAR' },
            { keys: ['email'], label: 'EMAIL' },
            { keys: ['address'], label: 'ADDRESS' }
        ];

        let found = 0;
        for (const f of fields) {
            let val = null;
            for (const k of f.keys) {
                if (info[k] && info[k] !== 'null' && info[k] !== 'N/A') {
                    val = String(info[k]).replace(/!/g, ', ');
                    break;
                }
            }
            if (val) {
                html += `<div class="result-item">
                    <span class="label">${f.label}</span>
                    <span class="value ${f.label === 'NAME' || f.label === 'PHONE' ? 'highlight' : ''}">${val}</span>
                </div>`;
                found++;
            }
        }

        if (found === 0) {
            html = `<div class="result-item"><span class="label">RAW</span><span class="value">${JSON.stringify(info)}</span></div>`;
        }

        resultContent.innerHTML = html;
        resultBox.classList.add('show');
        errorText.style.display = 'none';
    } else {
        resultBox.classList.remove('show');
        errorText.textContent = 'ERROR: No data found for this number.';
        errorText.style.display = 'block';
    }
}

async function searchNow() {
    const input = document.getElementById('serviceInput');
    const value = input.value.trim();
    const btn = document.getElementById('trackBtn');
    const errorText = document.getElementById('errorText');

    if (!/^[0-9]{10}$/.test(value)) {
        errorText.textContent = 'ERROR: Invalid format. Enter 10 digits.';
        errorText.style.display = 'block';
        return;
    }

    errorText.style.display = 'none';
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> PROCESSING...';
    document.getElementById('resultBox').classList.remove('show');

    const data = await callAPI(value);
    displayResults(data);

    btn.disabled = false;
    btn.innerHTML = '<i class="fas fa-search"></i> EXECUTE QUERY';
}

// Prevent copy & inspect
document.addEventListener('contextmenu', e => e.preventDefault());
document.addEventListener('keydown', e => {
    if (e.key === 'F12' || (e.ctrlKey && e.shiftKey && e.key === 'I')) e.preventDefault();
});

// Enter key trigger
document.getElementById('serviceInput').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') searchNow();
});
</script>
</body>
</html>
"""

# ============================================
# ROUTES
# ============================================
@app.route('/')
def index():
    return render_template_string(HTML_PAGE)

@app.route('/api/search')
def api_search():
    query = request.args.get('query', '').strip()

    if not query or not query.isdigit() or len(query) != 10:
        return jsonify({'status': 'error', 'message': 'Invalid number format'})

    try:
        target_url = f"{API_URL}?key={API_KEY}&type=number&num={query}"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

        response = requests.get(target_url, headers=headers, timeout=15, verify=False)

        if response.status_code == 200:
            return jsonify(response.json())
        else:
            return jsonify({'status': 'error', 'message': f'API Error: {response.status_code}'})

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

# ============================================
# BANNER
# ============================================
def print_terminal_banner():
    os.system('clear')
    GREEN = '\033[92m'
    CYAN = '\033[96m'
    RED = '\033[91m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

    banner = f"""{CYAN}
    ██╗   ██╗ ██████╗ ██╗     ██████╗  █████╗      ██████╗ ███████╗██╗███╗   ██╗████████╗
    ██║   ██║██╔═══██╗██║    ██╔════╝ ██╔══██╗    ██╔═══██╗██╔════╝██║████╗  ██║╚══██╔══╝
    ██║   ██║██║   ██║██║    ██║  ███╗███████║    ██║   ██║███████╗██║██╔██╗ ██║   ██║   
    ╚██╗ ██╔╝██║   ██║██║    ██║   ██║██╔══██║    ██║   ██║╚════██║██║██║╚██╗██║   ██║   
     ╚████╔╝ ╚██████╔╝███████╗╚██████╔╝██║  ██║    ╚██████╔╝███████║██║██║ ╚████║   ██║   
      ╚═══╝   ╚═════╝ ╚══════╝ ╚═════╝ ╚═╝  ╚═╝     ╚═════╝ ╚══════╝╚═╝╚═╝  ╚═══╝   ╚═╝   
    {RESET}"""
    
    for line in banner.split('\n'):
        print(line)
        time.sleep(0.05)

    print(f"{GREEN}========================================================================================={RESET}")
    print(f"{BOLD}{GREEN}                   [ VOLGA OSINT - INTELLIGENCE & SECURITY TOOL ]{RESET}")
    print(f"{GREEN}========================================================================================={RESET}\n")
    time.sleep(0.3)

    print(f"{CYAN}👉 Server Started Successfully!{RESET}")
    print(f"{CYAN}👉 Localhost URL:{RESET} {BOLD}{GREEN}http://127.0.0.1:5000{RESET}\n")
    
    print(f"{RED}(Press CTRL+C to stop the server){RESET}\n")

# ============================================
# MAIN
# ============================================
if __name__ == '__main__':
    print_terminal_banner()
    app.run(host='127.0.0.1', port=5000, debug=False)
