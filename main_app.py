from flask import Flask, render_template_string, request, send_from_directory
import subprocess
import serial.tools.list_ports
import os
import shutil

# === Configuration ===
PUTTY_PATH = r"C:\Users\DELL\Downloads\putty.exe"  # <- edit if needed
DATA_BITS = 8
PARITY = "n"
STOP_BITS = 1
FLOW_CONTROL = "N"

# === Flask App ===
app = Flask(__name__)

# Create static directory and copy logo
static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static')
if not os.path.exists(static_dir):
    os.makedirs(static_dir)

logo_source = r"C:\Users\DELL\Downloads\juniper logo.png"
logo_dest = os.path.join(static_dir, 'logo.png')

if os.path.exists(logo_source):
    shutil.copy2(logo_source, logo_dest)

HTML_TEMPLATE = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>JunOS Serial Launcher</title>
  <style>
    * {
      box-sizing: border-box;
    }
    
    body {
      font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Roboto", "Helvetica Neue", Arial, sans-serif;
      background: linear-gradient(135deg, #f8fff8 0%, #e8f5e8 25%, #f0f8f0 50%, #e8f5e8 75%, #f8fff8 100%);
      margin: 0;
      padding: 0;
      color: #2c5234;
      min-height: 100vh;
      overflow-x: hidden;
    }
    
    body::before {
      content: '';
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: radial-gradient(circle at 20% 80%, rgba(8, 203, 0, 0.02) 0%, transparent 50%),
                  radial-gradient(circle at 80% 20%, rgba(8, 203, 0, 0.01) 0%, transparent 50%);
      pointer-events: none;
      z-index: -1;
    }
    
    .container {
      max-width: 900px;
      margin: 0 auto;
      padding: 60px 30px;
      position: relative;
    }
    
    .header {
      text-align: center;
      margin-bottom: 60px;
      position: relative;
    }
    
    .header::before {
      content: '';
      position: absolute;
      top: -20px;
      left: 50%;
      transform: translateX(-50%);
      width: 100px;
      height: 3px;
      background: linear-gradient(90deg, transparent 0%, #08CB00 50%, transparent 100%);
      border-radius: 2px;
    }
    
    .header h1 {
      color: #2c5234;
      font-size: 3rem;
      margin: 0;
      font-weight: 600;
      letter-spacing: -1px;
    }
    
    .header .subtitle {
      color: #6c757d;
      font-size: 1.2rem;
      margin-top: 12px;
      font-weight: 400;
      letter-spacing: 0.5px;
    }
    
    .description {
      background: rgba(248, 255, 248, 0.9);
      border: 1px solid rgba(8, 203, 0, 0.15);
      border-radius: 12px;
      padding: 25px;
      margin-bottom: 40px;
      color: #495057;
      line-height: 1.6;
      font-size: 1rem;
      text-align: justify;
      box-shadow: 0 4px 12px rgba(8, 203, 0, 0.08);
      position: relative;
    }
    
    .description::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 2px;
      background: linear-gradient(90deg, transparent 0%, #08CB00 20%, #08CB00 80%, transparent 100%);
    }
    
    .description strong {
      color: #08CB00;
      font-weight: 700;
    }
    
    .card {
      background: rgba(255, 255, 255, 0.9);
      backdrop-filter: blur(10px);
      border: 1px solid rgba(8, 203, 0, 0.15);
      padding: 40px;
      border-radius: 16px;
      box-shadow: 
        0 8px 32px rgba(8, 203, 0, 0.08),
        0 2px 8px rgba(0, 0, 0, 0.05);
      position: relative;
    }
    
    .card::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 2px;
      background: linear-gradient(90deg, transparent 0%, #08CB00 20%, #08CB00 80%, transparent 100%);
    }
    
    .step {
      margin-bottom: 40px;
      position: relative;
      z-index: 1;
    }
    
    .step-title {
      display: flex;
      align-items: center;
      margin-bottom: 20px;
      font-weight: 600;
      color: #2c5234;
      font-size: 1.2rem;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    
    .step-number {
      background: linear-gradient(135deg, #08CB00 0%, #066600 100%);
      color: #ffffff;
      width: 32px;
      height: 32px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      font-weight: 600;
      margin-right: 15px;
      box-shadow: 0 2px 8px rgba(8, 203, 0, 0.2);
    }
    
    .port-note {
      background: rgba(255, 193, 7, 0.1);
      border: 1px solid rgba(255, 193, 7, 0.3);
      border-radius: 8px;
      padding: 12px 16px;
      margin-bottom: 20px;
      color: #856404;
      font-size: 0.95rem;
      font-weight: 500;
      display: flex;
      align-items: center;
      gap: 8px;
    }
    
    .port-note::before {
      content: "⚠️";
      font-size: 1.1rem;
    }
    
    .show-ports-btn {
      background: linear-gradient(135deg, #08CB00 0%, #066600 100%);
      color: #ffffff;
      border: none;
      padding: 14px 24px;
      border-radius: 12px;
      font-size: 16px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.3s ease;
      box-shadow: 0 4px 12px rgba(8, 203, 0, 0.2);
      display: flex;
      align-items: center;
      gap: 10px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    
    .show-ports-btn:hover {
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(8, 203, 0, 0.25);
    }
    
    .show-ports-btn:active {
      transform: translateY(0);
    }
    
    .ports-container {
      display: none;
      margin-top: 20px;
      padding: 20px;
      background: rgba(248, 255, 248, 0.8);
      border-radius: 12px;
      border: 1px solid rgba(8, 203, 0, 0.1);
    }
    
    .ports-container.show {
      display: block;
      animation: slideDownFade 0.4s ease;
    }
    
    @keyframes slideDownFade {
      from { 
        opacity: 0; 
        transform: translateY(-10px); 
      }
      to { 
        opacity: 1; 
        transform: translateY(0); 
      }
    }
    
    .port-option {
      background: rgba(255, 255, 255, 0.9);
      border: 1px solid rgba(8, 203, 0, 0.15);
      border-radius: 12px;
      padding: 16px 20px;
      margin-bottom: 12px;
      cursor: pointer;
      transition: all 0.3s ease;
      display: flex;
      justify-content: space-between;
      align-items: center;
      position: relative;
    }
    
    .port-option::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 3px;
      height: 100%;
      background: linear-gradient(180deg, #08CB00 0%, #066600 100%);
      transform: scaleY(0);
      transition: transform 0.3s ease;
    }
    
    .port-option:hover::before {
      transform: scaleY(1);
    }
    
    .port-option:hover {
      border-color: rgba(8, 203, 0, 0.3);
      background: rgba(248, 255, 248, 0.9);
      transform: translateX(4px);
      box-shadow: 0 4px 12px rgba(8, 203, 0, 0.1);
    }
    
    .port-option.selected {
      background: linear-gradient(135deg, rgba(8, 203, 0, 0.08) 0%, rgba(6, 102, 0, 0.05) 100%);
      border-color: #08CB00;
      color: #2c5234;
      font-weight: 600;
      box-shadow: 0 6px 20px rgba(8, 203, 0, 0.15);
    }
    
    .port-option.selected::before {
      transform: scaleY(1);
    }
    
    .port-device {
      font-weight: 700;
      color: #08CB00;
      font-size: 1rem;
      letter-spacing: 0.3px;
    }
    
    .port-option.selected .port-device {
      color: #2c5234;
    }
    
    .port-description {
      color: #6c757d;
      font-size: 0.9rem;
      font-weight: 400;
    }
    
    .port-option.selected .port-description {
      color: #495057;
    }
    
    .selected-port-display {
      display: none;
      background: linear-gradient(135deg, #08CB00 0%, #066600 100%);
      color: #ffffff;
      padding: 16px 20px;
      border-radius: 12px;
      margin-top: 20px;
      font-weight: 600;
      text-align: center;
      box-shadow: 0 4px 12px rgba(8, 203, 0, 0.2);
      border: 1px solid rgba(8, 203, 0, 0.2);
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    
    .selected-port-display.show {
      display: block;
      animation: slideDownFade 0.4s ease;
    }
    
    .connection-section {
      display: none;
      margin-top: 25px;
      padding: 20px;
      background: rgba(248, 255, 248, 0.8);
      border-radius: 12px;
      border: 1px solid rgba(8, 203, 0, 0.1);
    }
    
    .connection-section.show {
      display: block;
      animation: slideDownFade 0.4s ease;
    }
    
    .connection-form {
      display: flex;
      gap: 20px;
      align-items: end;
    }
    
    .baud-group {
      flex: 1;
    }
    
    .baud-label {
      display: block;
      margin-bottom: 10px;
      font-weight: 600;
      color: #2c5234;
      font-size: 1rem;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    
    .baud-input {
      width: 100%;
      padding: 12px 16px;
      border: 2px solid rgba(8, 203, 0, 0.2);
      border-radius: 10px;
      font-size: 16px;
      background: rgba(255, 255, 255, 0.9);
      color: #2c5234;
      font-weight: 500;
      transition: all 0.3s ease;
      -webkit-appearance: none;
      -moz-appearance: textfield;
    }
    
    .baud-input::-webkit-outer-spin-button,
    .baud-input::-webkit-inner-spin-button {
      -webkit-appearance: none;
      margin: 0;
    }
    
    .baud-input:focus {
      outline: none;
      border-color: #08CB00;
      box-shadow: 0 0 0 3px rgba(8, 203, 0, 0.1);
      background: rgba(255, 255, 255, 1);
    }
    
    .baud-input::placeholder {
      color: rgba(44, 82, 52, 0.4);
    }
    
    .connect-btn {
      background: linear-gradient(135deg, #dc3545 0%, #c82333 100%);
      color: #ffffff;
      border: none;
      padding: 14px 24px;
      border-radius: 12px;
      font-size: 16px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.3s ease;
      box-shadow: 0 4px 12px rgba(220, 53, 69, 0.2);
      white-space: nowrap;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    
    .connect-btn:hover {
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(220, 53, 69, 0.25);
    }
    
    .connect-btn:active {
      transform: translateY(0);
    }
    
    .message {
      margin-top: 20px;
      padding: 16px 20px;
      border-radius: 12px;
      text-align: center;
      font-weight: 600;
      background: rgba(8, 203, 0, 0.08);
      border: 1px solid rgba(8, 203, 0, 0.2);
      color: #2c5234;
      box-shadow: 0 4px 12px rgba(8, 203, 0, 0.1);
      font-size: 1rem;
      text-transform: uppercase;
      letter-spacing: 0.3px;
    }
    
    .hint {
      margin-top: 25px;
      padding: 20px;
      background: rgba(248, 255, 248, 0.8);
      border-radius: 12px;
      border-left: 4px solid #08CB00;
      color: #495057;
      font-size: 14px;
      line-height: 1.5;
      box-shadow: 0 2px 8px rgba(8, 203, 0, 0.05);
    }
    
    .hint strong {
      color: #08CB00;
      font-weight: 700;
    }
    
    .hint code {
      background: rgba(8, 203, 0, 0.1);
      padding: 3px 6px;
      border-radius: 4px;
      font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
      color: #08CB00;
      font-weight: 600;
      font-size: 13px;
      border: 1px solid rgba(8, 203, 0, 0.15);
    }
    
    .icon {
      width: 20px;
      height: 20px;
      fill: currentColor;
      filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.3));
    }
    
    /* Test button styling */
    .test-port-btn {
      background: rgba(8, 203, 0, 0.08) !important;
      border: 1px solid rgba(8, 203, 0, 0.2) !important;
      color: #08CB00 !important;
      padding: 6px 12px !important;
      border-radius: 6px !important;
      cursor: pointer !important;
      font-size: 11px !important;
      font-weight: 600 !important;
      text-transform: uppercase !important;
      letter-spacing: 0.3px !important;
      transition: all 0.3s ease !important;
    }
    
    .test-port-btn:hover {
      background: rgba(8, 203, 0, 0.12) !important;
      border-color: #08CB00 !important;
      transform: scale(1.02) !important;
      box-shadow: 0 2px 8px rgba(8, 203, 0, 0.2) !important;
    }
    
    .test-port-btn:disabled {
      opacity: 0.6 !important;
      cursor: not-allowed !important;
    }
    
    /* Available button styling */
    .test-port-btn.available {
      background: rgba(0, 123, 255, 0.08) !important;
      border-color: rgba(0, 123, 255, 0.2) !important;
      color: #007bff !important;
    }
    
    .test-port-btn.available:hover {
      background: rgba(0, 123, 255, 0.12) !important;
      border-color: #007bff !important;
      box-shadow: 0 2px 8px rgba(0, 123, 255, 0.2) !important;
    }
    
    /* In use button styling */
    .test-port-btn.in-use {
      background: rgba(220, 53, 69, 0.08) !important;
      border-color: rgba(220, 53, 69, 0.2) !important;
      color: #dc3545 !important;
    }
    
    .test-port-btn.in-use:hover {
      background: rgba(220, 53, 69, 0.12) !important;
      border-color: #dc3545 !important;
      box-shadow: 0 2px 8px rgba(220, 53, 69, 0.2) !important;
    }
    
    /* Configure Management Port button */
    .configure-btn {
      background: linear-gradient(135deg, #075b9e 0%, #054a7a 100%);
      color: #ffffff;
      border: none;
      padding: 16px 32px;
      border-radius: 12px;
      font-size: 16px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.3s ease;
      box-shadow: 0 4px 12px rgba(7, 91, 158, 0.2);
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-top: 30px;
      width: 100%;
    }
    
    .configure-btn:hover {
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(7, 91, 158, 0.25);
    }
    
    .configure-btn:active {
      transform: translateY(0);
    }
    
    /* Disabled port option styling */
    .port-option.disabled {
      background: rgba(220, 53, 69, 0.05);
      border-color: rgba(220, 53, 69, 0.1);
      cursor: not-allowed;
      opacity: 0.6;
    }

    .port-option.disabled:hover {
      transform: none;
      background: rgba(220, 53, 69, 0.05);
      border-color: rgba(220, 53, 69, 0.1);
      box-shadow: none;
    }

    .port-option.disabled .port-device {
      color: #dc3545;
    }

    .port-option.disabled .port-description {
      color: #dc3545;
    }
    
    /* Logo styling */
    .logo {
      position: absolute;
      top: 20px;
      left: 20px;
      width: 60px;
      height: 60px;
      z-index: 10;
    }

    /* Loading indicator */
    .loading-indicator {
      display: none;
      position: fixed;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      background: rgba(255, 255, 255, 0.95);
      padding: 20px;
      border-radius: 12px;
      box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
      z-index: 1000;
      text-align: center;
      border: 2px solid #08CB00;
    }

    .loading-indicator.show {
      display: block;
    }

    .spinner {
      border: 3px solid #f3f3f3;
      border-top: 3px solid #08CB00;
      border-radius: 50%;
      width: 30px;
      height: 30px;
      animation: spin 1s linear infinite;
      margin: 0 auto 10px;
    }

    @keyframes spin {
      0% { transform: rotate(0deg); }
      100% { transform: rotate(360deg); }
    }
  </style>
</head>
<body>
  
  <div class="loading-indicator" id="loadingIndicator">
    <div class="spinner"></div>
    <div>Testing port availability...</div>
  </div>
  
  <div class="container">
    <div class="header">
      <h1>JunOS Serial Launcher</h1>
      <div class="subtitle">Network Device Terminal Access</div>
    </div>
    
    <div class="description">
      <strong>Junos switches</strong> are enterprise-grade network switches from <strong>Juniper Networks</strong> that run on the Junos operating system, a stable and modular OS designed for high performance and reliability. They are widely used in data centers, enterprises, and service provider networks for tasks like <strong>Layer 2/Layer 3 switching</strong>, <strong>routing</strong>, and <strong>security</strong>. Junos switches offer consistent CLI, automation support, and advanced features such as <strong>VLANs</strong>, <strong>link aggregation</strong>, <strong>QoS</strong>, and <strong>network segmentation</strong>, making them suitable for scalable and secure network deployments.
    </div>
    
    <div class="card">
      <form method="post" action="/connect" id="connectionForm">
        <!-- Step 1: COM Port Selection -->
        <div class="step">
          <div class="step-title">
            <div class="step-number">1</div>
            Select COM Port
          </div>
          
          <div class="port-note">
            Before selecting a port, test the ports to check for their availability
          </div>
          
          <button type="button" class="show-ports-btn" onclick="togglePorts()">
            <svg class="icon" viewBox="0 0 24 24">
              <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.58L19 8l-9 9z"/>
            </svg>
            Show Available Ports
          </button>
          
          <div class="ports-container" id="portsContainer">
            {% for port in ports %}
              <div class="port-option" onclick="selectPortWithTest('{{ port.device }}', '{{ port.description }}', event)">
                <div>
                  <div class="port-device">{{ port.device }}</div>
                  <div class="port-description">{{ port.description }}</div>
                </div>
                <div class="port-status" id="status-{{ port.device }}">
                  <button type="button" class="test-port-btn" onclick="event.stopPropagation(); testPort('{{ port.device }}')" style="margin-left: 10px; padding: 4px 8px; border: 1px solid #28a745; background: transparent; color: #28a745; border-radius: 4px; cursor: pointer; font-size: 12px;">Test</button>
                </div>
              </div>
            {% endfor %}
          </div>
          
          <div class="selected-port-display" id="selectedPortDisplay">
            <span id="selectedPortText"></span>
          </div>
          
          <input type="hidden" name="com_port" id="comPortInput" required>
        </div>
        
        <!-- Step 2: Connection Settings -->
        <div class="step connection-section" id="connectionSection">
          <div class="step-title">
            <div class="step-number">2</div>
            Connection Settings
          </div>
          
          <div class="connection-form">
            <div class="baud-group">
              <label class="baud-label" for="baud">Baud Rate</label>
              <input type="number" class="baud-input" id="baud" name="baud" placeholder="Enter baud rate" min="300" max="921600" required>
            </div>
            <button type="submit" class="connect-btn">
              <svg class="icon" viewBox="0 0 24 24" style="margin-right: 8px;">
                <path d="M8 5v14l11-7z"/>
              </svg>
              Open Terminal
            </button>
          </div>
        </div>
      </form>
      
      {% if message %}
        <div class="message">{{ message }}</div>
      {% endif %}
      
      <div class="hint">
        💡 <strong>Troubleshooting Tips:</strong><br>
        • Ensure <code>PUTTY_PATH</code> is correctly configured<br>
        • Close Device Manager, Arduino IDE, or other serial applications<br>
        • Try unplugging and reconnecting the USB-to-Serial adapter<br>
        • Check Windows Device Manager for COM port conflicts<br>
        • Run this application as Administrator if permission issues occur
      </div>
      
      {% if show_configure %}
      <div id="configureSection">
        <button type="button" class="configure-btn" onclick="window.location.href='/configure'">
          <svg class="icon" viewBox="0 0 24 24" style="margin-right: 8px;">
            <path d="M12 15.5A3.5 3.5 0 0 1 8.5 12A3.5 3.5 0 0 1 12 8.5a3.5 3.5 0 0 1 3.5 3.5 3.5 3.5 0 0 1-3.5 3.5m7.43-2.53c.04-.32.07-.64.07-.97 0-.33-.03-.66-.07-1l2.11-1.63c.19-.15.24-.42.12-.64l-2-3.46c-.12-.22-.39-.31-.61-.22l-2.49 1c-.52-.39-1.06-.73-1.69-.98l-.37-2.65A.506.506 0 0 0 14 2h-4c-.25 0-.46.18-.5.42l-.37 2.65c-.63.25-1.17.59-1.69.98l-2.49-1c-.22-.09-.49 0-.61.22l-2 3.46c-.13.22-.07.49.12.64L4.57 11c-.04.34-.07.67-.07 1 0 .33.03.65.07.97l-2.11 1.66c-.19.15-.25.42-.12.64l2 3.46c.12.22.39.3.61.22l2.49-1.01c.52.4 1.06.74 1.69.99l.37 2.65c.04.24.25.42.5.42h4c.25 0 .46-.18.5-.42l.37-2.65c.63-.26 1.17-.59 1.69-.99l2.49 1.01c.22.08.49 0 .61-.22l2-3.46c.12-.22.07-.49-.12-.64l-2.11-1.66Z"/>
          </svg>
          Configure Management Port
        </button>
      </div>
      {% endif %}
    </div>
  </div>

  <script>
    let portsVisible = false;
    let selectedPort = null;
    let portStatuses = {};
    
    function togglePorts() {
      const container = document.getElementById('portsContainer');
      const btn = document.querySelector('.show-ports-btn');
      
      if (!portsVisible) {
        // Show ports for first time
        container.classList.add('show');
        portsVisible = true;
      } else {
        // User clicked "Change Port Selection" - reset everything
        resetPortSelection();
      }
    }
    
    function resetPortSelection() {
      const container = document.getElementById('portsContainer');
      const btn = document.querySelector('.show-ports-btn');
      
      // Show all ports again
      document.querySelectorAll('.port-option').forEach(opt => {
        opt.style.display = 'flex';
        opt.classList.remove('selected');
      });
      
      // Hide selected port display
      document.getElementById('selectedPortDisplay').classList.remove('show');
      
      // Hide connection section
      document.getElementById('connectionSection').classList.remove('show');
      
      // Reset button text
      btn.innerHTML = `
        <svg class="icon" viewBox="0 0 24 24">
          <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.58L19 8l-9 9z"/>
        </svg>
        Show Available Ports
      `;
      
      // Clear form value
      document.getElementById('comPortInput').value = '';
      selectedPort = null;
    }
    
    // Function to show loading indicator
    function showLoading() {
      document.getElementById('loadingIndicator').classList.add('show');
    }
    
    // Function to hide loading indicator
    function hideLoading() {
      document.getElementById('loadingIndicator').classList.remove('show');
    }
    
    // New function for automatic port testing when clicked
    async function selectPortWithTest(device, description, clickEvent) {
      // Store the event for later use
      const targetElement = clickEvent ? clickEvent.target.closest('.port-option') : null;
      
      // Show loading indicator
      showLoading();
      
      try {
        // First test the port availability
        const response = await fetch('/test_port', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
          },
          body: `port=${device}`
        });
        
        const result = await response.json();
        
        // Hide loading indicator
        hideLoading();
        
        if (!result.available) {
          // Show popup if port is not available
          alert(`Port ${device} is not available for use.\n\nReason: ${result.message}\n\nPlease select a different port or close any applications that might be using this port.`);
          return;
        }
        
        // If port is available, proceed with selection
        proceedWithPortSelection(device, description, targetElement);
        
      } catch (error) {
        hideLoading();
        alert(`Error testing port ${device}. Please try again or test the port manually using the Test button.\n\nError details: ${error.message}`);
        console.error('Port test error:', error);
      }
    }
    
    // Function to proceed with port selection (extracted from original selectPort function)
    function proceedWithPortSelection(device, description, targetElement) {
      // Remove previous selection
      document.querySelectorAll('.port-option').forEach(opt => {
        opt.classList.remove('selected');
      });
      
      // Mark current selection - use the passed element or find it
      const portOptionElement = targetElement || document.querySelector(`[onclick*="${device}"]`);
      if (portOptionElement) {
        portOptionElement.classList.add('selected');
      }
      
      // Hide other options
      document.querySelectorAll('.port-option').forEach(opt => {
        if (!opt.classList.contains('selected')) {
          opt.style.display = 'none';
        }
      });
      
      // Show selected port display
      const selectedDisplay = document.getElementById('selectedPortDisplay');
      const selectedText = document.getElementById('selectedPortText');
      selectedText.textContent = `Selected: ${device} - ${description}`;
      selectedDisplay.classList.add('show');
      
      // Set form value
      document.getElementById('comPortInput').value = device;
      selectedPort = device;
      
      // Show connection section
      document.getElementById('connectionSection').classList.add('show');
      
      // Update button text
      const btn = document.querySelector('.show-ports-btn');
      btn.innerHTML = `
        <svg class="icon" viewBox="0 0 24 24">
          <path d="M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z"/>
        </svg>
        Change Port Selection
      `;
    }
    
    // Keep the original selectPort function for backward compatibility (if needed)
    function selectPort(device, description) {
      // Check if port is in use
      if (portStatuses[device] === 'in-use') {
        alert(`Port ${device} is currently in use and cannot be selected. Please choose a different port.`);
        return;
      }
      
      proceedWithPortSelection(device, description);
    }
    
    async function testPort(portDevice) {
      const statusElement = document.getElementById(`status-${portDevice}`);
      const testBtn = statusElement.querySelector('.test-port-btn');
      
      // Show testing state
      testBtn.textContent = 'Testing...';
      testBtn.disabled = true;
      
      try {
        const response = await fetch('/test_port', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
          },
          body: `port=${portDevice}`
        });
        
        const result = await response.json();
        
        if (result.available) {
          testBtn.textContent = '✓ Available';
          testBtn.className = 'test-port-btn available';
          portStatuses[portDevice] = 'available';
        } else {
          testBtn.textContent = '✗ In Use';
          testBtn.className = 'test-port-btn in-use';
          testBtn.title = result.message;
          portStatuses[portDevice] = 'in-use';
          
          // Mark the port option as disabled
          const portOption = testBtn.closest('.port-option');
          portOption.classList.add('disabled');
        }
        
      } catch (error) {
        testBtn.textContent = '? Error';
        testBtn.className = 'test-port-btn';
      }
      
      testBtn.disabled = false;
      
      // Reset after 3 seconds
      setTimeout(() => {
        testBtn.textContent = 'Test';
        testBtn.className = 'test-port-btn';
        testBtn.title = '';
        
        // Remove disabled class if it was added
        const portOption = testBtn.closest('.port-option');
        if (portOption) {
          portOption.classList.remove('disabled');
        }
        
        // Clear port status
        delete portStatuses[portDevice];
      }, 3000);
    }
  </script>
</body>
</html>
"""

# === Function to test COM port availability ===
def test_com_port(com_port):
    """Test if COM port is available and accessible"""
    import serial
    try:
        # Try to open the port briefly to test availability
        ser = serial.Serial(com_port, 9600, timeout=1)
        ser.close()
        return True, "Port is available"
    except serial.SerialException as e:
        if "could not open port" in str(e).lower():
            return False, f"Port {com_port} is already in use or not accessible"
        elif "access is denied" in str(e).lower():
            return False, f"Access denied to {com_port}. Check permissions or close other applications using this port"
        elif "system cannot find" in str(e).lower():
            return False, f"Port {com_port} not found. Device may be disconnected"
        else:
            return False, f"Port error: {str(e)}"
    except Exception as e:
        return False, f"Unexpected error: {str(e)}"

# === Function to launch PuTTY ===
def launch_putty(com_port, baud):
    serial_cfg = f"{baud},{DATA_BITS},{PARITY},{STOP_BITS},{FLOW_CONTROL}"
    cmd = f'"{PUTTY_PATH}" -serial {com_port} -sercfg {serial_cfg}'
    subprocess.Popen(cmd, shell=True)

# === Routes ===
@app.route("/", methods=["GET"])
def index():
    ports = serial.tools.list_ports.comports()
    return render_template_string(HTML_TEMPLATE, ports=ports, message=None)

@app.route("/static/<filename>")
def static_files(filename):
    return send_from_directory(static_dir, filename)

@app.route("/configure")
def configure():
    """Redirect to the management configuration module"""
    from flask import redirect, url_for
    # Since we're running the management config on a different port,
    # we'll redirect to that application
    return redirect("http://localhost:5001/")

@app.route("/test_port", methods=["POST"])
def test_port():
    from flask import jsonify
    port = request.form.get("port")
    if not port:
        return jsonify({"available": False, "message": "No port specified"})
    
    available, message = test_com_port(port)
    return jsonify({"available": available, "message": message})

@app.route("/connect", methods=["POST"])
def connect():
    ports = serial.tools.list_ports.comports()
    selected_port = request.form.get("com_port")
    baud = request.form.get("baud", "115200").strip()

    if not selected_port:
        message = "No COM port selected."
        return render_template_string(HTML_TEMPLATE, ports=ports, message=message)

    # Test COM port availability before launching PuTTY
    port_available, port_status = test_com_port(selected_port)
    
    if not port_available:
        message = f"❌ Cannot connect: {port_status}"
        return render_template_string(HTML_TEMPLATE, ports=ports, message=message)

    try:
        launch_putty(selected_port, baud)
        message = f"✅ PuTTY launched successfully on {selected_port} at {baud} baud. If terminal doesn't appear, check if PuTTY path is correct."
        show_configure = True
    except Exception as e:
        message = f"❌ Error launching PuTTY: {e}"
        show_configure = False

    return render_template_string(HTML_TEMPLATE, ports=ports, message=message, show_configure=show_configure)

# === Run Server ===
if __name__ == "__main__":
    app.run(debug=True, port=5000)