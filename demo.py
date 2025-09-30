from flask import Flask, render_template_string, request, jsonify
import time

# NOTE: pyautogui, pygetwindow, and subprocess are removed as they are not needed for simulation.

# === Flask App ===
app = Flask(__name__)

# === Management Port Configuration Template ===
# The entire HTML/CSS/JS template from your original code goes here.
# It is copied exactly as you provided it.
MANAGEMENT_CONFIG_TEMPLATE = """
<!doctype html>
<html>
<head>
    <meta charset="utf-8">
    <title>Management Port Configuration</title>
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
        }
        
        .container {
            max-width: 900px;
            margin: 0 auto;
            padding: 60px 30px;
            position: relative;
        }
        
        .header {
            text-align: center;
            margin-bottom: 40px;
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
            font-size: 2.8rem;
            margin: 0;
            font-weight: 600;
            letter-spacing: -1px;
        }
        
        .info-section {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(8, 203, 0, 0.15);
            padding: 30px;
            border-radius: 16px;
            box-shadow: 0 8px 32px rgba(8, 203, 0, 0.08);
            margin-bottom: 30px;
        }
        
        .info-text {
            color: #000000;
            font-size: 1rem;
            line-height: 1.6;
            margin: 0;
            text-align: justify;
        }
        
        .login-section {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(8, 203, 0, 0.15);
            padding: 30px;
            border-radius: 16px;
            box-shadow: 0 8px 32px rgba(8, 203, 0, 0.08);
            margin-bottom: 20px;
        }
        
        .login-title {
            color: #2c5234;
            font-size: 1.4rem;
            font-weight: 600;
            margin-bottom: 20px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        .form-label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #2c5234;
            font-size: 1rem;
        }
        
        .form-input {
            width: 100%;
            padding: 12px 16px;
            border: 2px solid rgba(8, 203, 0, 0.2);
            border-radius: 10px;
            font-size: 16px;
            background: rgba(255, 255, 255, 0.9);
            color: #2c5234;
            font-weight: 500;
            transition: all 0.3s ease;
        }
        
        .form-input:focus {
            outline: none;
            border-color: #08CB00;
            box-shadow: 0 0 0 3px rgba(8, 203, 0, 0.1);
            background: rgba(255, 255, 255, 1);
        }
        
        .login-btn {
            background: linear-gradient(135deg, #08CB00 0%, #066600 100%);
            color: #ffffff;
            border: none;
            padding: 14px 28px;
            border-radius: 12px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(8, 203, 0, 0.2);
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .login-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(8, 203, 0, 0.25);
        }
        
        .login-btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }
        
        .success-message {
            color: #007bff;
            font-size: 1.1rem;
            font-weight: 600;
            text-align: center;
            margin: 20px 0;
            padding: 15px;
            background: rgba(0, 123, 255, 0.1);
            border-radius: 10px;
            border: 1px solid rgba(0, 123, 255, 0.2);
        }
        
        .config-btn, .delete-btn, .reset-btn, .enable-ssh-btn {
            background: linear-gradient(135deg, #dc3545 0%, #c82333 100%);
            color: #ffffff;
            border: none;
            padding: 16px 32px;
            border-radius: 12px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(220, 53, 69, 0.2);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin: 20px 0;
            width: 100%;
        }
        
        .config-btn:hover, .delete-btn:hover, .reset-btn:hover, .enable-ssh-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(220, 53, 69, 0.25);
        }
        
        .config-btn:disabled, .delete-btn:disabled, .reset-btn:disabled, .enable-ssh-btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }
        
        .config-btn.processing, .delete-btn.processing, .reset-btn.processing, .enable-ssh-btn.processing {
            background: linear-gradient(135deg, #ffc107 0%, #e0a800 100%);
            color: #000000;
        }
        
        .status-message {
            color: #28a745;
            font-size: 1rem;
            font-weight: 600;
            text-align: center;
            margin: 20px 0;
            padding: 15px;
            background: rgba(40, 167, 69, 0.1);
            border-radius: 10px;
            border: 1px solid rgba(40, 167, 69, 0.2);
        }
        
        .error-message {
            color: #dc3545;
            font-size: 1rem;
            font-weight: 600;
            margin: 20px 0;
            padding: 15px;
            background: rgba(220, 53, 69, 0.1);
            border-radius: 10px;
            border: 1px solid rgba(220, 53, 69, 0.2);
        }
        
        .next-btn {
            background: linear-gradient(135deg, #007bff 0%, #0056b3 100%);
            color: #ffffff;
            border: none;
            padding: 14px 28px;
            border-radius: 12px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(0, 123, 255, 0.2);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin: 20px 0;
            width: 100%;
        }
        
        .next-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 123, 255, 0.25);
        }
        
        .back-btn {
            background: linear-gradient(135deg, #6c757d 0%, #5a6268 100%);
            color: #ffffff;
            border: none;
            padding: 12px 24px;
            border-radius: 10px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            text-decoration: none;
            display: inline-block;
            margin-top: 20px;
        }
        
        .back-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(108, 117, 125, 0.25);
        }
        
        .hidden {
            display: none !important;
        }
        
        .loading {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            border-top-color: #ffffff;
            animation: spin 1s ease-in-out infinite;
            margin-right: 10px;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        .note {
            background: rgba(255, 193, 7, 0.1);
            border: 1px solid rgba(255, 193, 7, 0.3);
            border-radius: 8px;
            padding: 12px 16px;
            margin-bottom: 15px;
            color: #856404;
            font-size: 0.95rem;
            font-weight: 500;
        }
        
        .complete-message {
            color: #28a745;
            font-size: 1.2rem;
            font-weight: 600;
            text-align: center;
            margin: 30px 0;
            padding: 20px;
            background: rgba(40, 167, 69, 0.1);
            border-radius: 12px;
            border: 1px solid rgba(40, 167, 69, 0.2);
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Management Port Configuration</h1>
        </div>
        
        <div id="initialContent">
            <div class="info-section">
                <p class="info-text">
                    In Junos switches, the management port (em0 or fxp0 depending on the platform) is a dedicated out-of-band interface used only for managing the device, separate from the data traffic. It allows administrators to connect to the switch for tasks like configuration, monitoring, or troubleshooting without interfering with production traffic. To configure it, you assign an IP address and subnet to the management interface under the [edit interfaces] hierarchy, and then set a default route under [edit routing-options] so the switch can be reached remotely. This ensures secure and reliable access for management purposes, even if the in-band network is down.
                </p>
            </div>
            
            <div class="login-section" id="loginSection">
                <h3 class="login-title">Device Login</h3>
                <form id="loginForm">
                    <div class="form-group">
                        <label class="form-label" for="username">Username</label>
                        <input type="text" class="form-input" id="username" name="username" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label" for="password">Password</label>
                        <input type="password" class="form-input" id="password" name="password" required>
                    </div>
                    <button type="submit" class="login-btn" id="loginBtn">
                        Login
                    </button>
                </form>
            </div>
            
            <div class="login-section hidden" id="successSection">
                <div class="success-message">
                    Login Successful
                </div>
                <button type="button" class="config-btn" id="configBtn">
                    Enter Configuration Mode
                </button>
            </div>
            
            <div class="login-section hidden" id="configStatusSection">
                <div class="status-message">
                    PuTTY terminal now in configuration mode.
                </div>
                <button type="button" class="next-btn" id="nextBtn">
                    Go Next
                </button>
            </div>
        </div>
        
        <div id="configContent" class="hidden">
            <div class="info-section">
                <p class="info-text">
                    In this configuration, the <strong>root password</strong> for the Junos switch is set using plain-text authentication, ensuring secure login credentials. The <strong>SSH service</strong> is then enabled, allowing remote and encrypted management access to the device. Finally, the <strong>management interface (me0.0)</strong> is assigned the IP address <code>192.17.1.1/16</code>, which provides a dedicated out-of-band management connection for administrators to access and manage the switch.
                </p>
            </div>
            
            <div class="login-section" id="deleteSection">
                <div class="note">
                    We will delete any pre-existing configurations in the switch. Any preset information will be deleted. 
                </div>
                <button type="button" class="delete-btn" id="deleteBtn">
                    Delete
                </button>
            </div>
            
            <div class="login-section hidden" id="passwordSection">
                <h3 class="login-title">Set New Credentials</h3>
                <div class="form-group">
                    <label class="form-label" for="newUsername">New Username</label>
                    <input type="text" class="form-input" id="newUsername" required>
                </div>
                <div class="form-group">
                    <label class="form-label" for="newPassword">New Password</label>
                    <input type="password" class="form-input" id="newPassword" required>
                </div>
                <button type="button" class="reset-btn" id="resetBtn">
                    Reset
                </button>
            </div>
            
            <div class="login-section hidden" id="sshSection">
                <button type="button" class="enable-ssh-btn" id="enableSshBtn">
                    Enable SSH
                </button>
            </div>
            
            <div class="hidden" id="completeSection">
                <div class="complete-message">
                    We have reset the switch successfully. We will now start configuring the management IP.
                </div>
                <button type="button" class="next-btn" id="ipConfigBtn">
                    Go Next
                </button>
            </div>
        </div>
        
        <div id="errorSection" class="error-message hidden"></div>
        
        <div style="text-align: center;">
            <a href="/" class="back-btn">← Back to Main</a>
        </div>
    </div>

    <script>
        let currentState = 'login';
        
        function showError(message) {
            const errorSection = document.getElementById('errorSection');
            errorSection.textContent = message;
            errorSection.classList.remove('hidden');
            setTimeout(() => {
                errorSection.classList.add('hidden');
            }, 10000);
        }
        
        async function executeCommand(command, expectedSuccess, errorMessage) {
            try {
                const response = await fetch('/execute_command', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        command: command,
                        expected: expectedSuccess
                    })
                });
                
                const result = await response.json();
                
                if (!result.success) {
                    showError(errorMessage + ': ' + result.error);
                    return false;
                }
                
                return true;
            } catch (error) {
                showError(errorMessage + ': ' + error.message);
                return false;
            }
        }
        
        document.getElementById('loginForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;
            const loginBtn = document.getElementById('loginBtn');
            
            loginBtn.disabled = true;
            loginBtn.innerHTML = '<span class="loading"></span>Logging in...';
            
            const success = await executeCommand(username, 'login:', 'Login failed');
            
            if (success) {
                const passwordSuccess = await executeCommand(password, '%', 'Password entry failed');
                
                if (passwordSuccess) {
                    document.getElementById('loginSection').classList.add('hidden');
                    document.getElementById('successSection').classList.remove('hidden');
                    currentState = 'success';
                } else {
                    loginBtn.disabled = false;
                    loginBtn.innerHTML = 'Login';
                }
            } else {
                loginBtn.disabled = false;
                loginBtn.innerHTML = 'Login';
            }
        });
        
        document.getElementById('configBtn').addEventListener('click', async function() {
            const configBtn = document.getElementById('configBtn');
            
            configBtn.disabled = true;
            configBtn.classList.add('processing');
            configBtn.innerHTML = 'Entering Configuration Mode...';
            
            const success = await executeCommand('cli', '%', 'CLI entry failed');
            
            if (success) {
                const editSuccess = await executeCommand('edit', '#', 'Configuration mode entry failed');
                
                if (editSuccess) {
                    document.getElementById('successSection').classList.add('hidden');
                    document.getElementById('configStatusSection').classList.remove('hidden');
                    currentState = 'configured';
                } else {
                    configBtn.disabled = false;
                    configBtn.classList.remove('processing');
                    configBtn.innerHTML = 'Enter Configuration Mode';
                }
            } else {
                configBtn.disabled = false;
                configBtn.classList.remove('processing');
                configBtn.innerHTML = 'Enter Configuration Mode';
            }
        });
        
        document.getElementById('nextBtn').addEventListener('click', function() {
            document.getElementById('initialContent').classList.add('hidden');
            document.getElementById('configContent').classList.remove('hidden');
        });
        
        document.getElementById('deleteBtn').addEventListener('click', async function() {
            const deleteBtn = document.getElementById('deleteBtn');
            
            deleteBtn.disabled = true;
            deleteBtn.classList.add('processing');
            deleteBtn.innerHTML = 'Deleting...';
            
            const deleteSuccess = await executeCommand('delete', 'Delete everything under this level? [yes,no]', 'Delete command failed');
            
            if (deleteSuccess) {
                const confirmSuccess = await executeCommand('yes', '#', 'Confirmation failed');
                
                if (confirmSuccess) {
                    document.getElementById('deleteSection').classList.add('hidden');
                    document.getElementById('passwordSection').classList.remove('hidden');
                } else {
                    deleteBtn.disabled = false;
                    deleteBtn.classList.remove('processing');
                    deleteBtn.innerHTML = 'Delete';
                }
            } else {
                deleteBtn.disabled = false;
                deleteBtn.classList.remove('processing');
                deleteBtn.innerHTML = 'Delete';
            }
        });
        
        document.getElementById('resetBtn').addEventListener('click', async function() {
            const resetBtn = document.getElementById('resetBtn');
            const newUsername = document.getElementById('newUsername').value;
            const newPassword = document.getElementById('newPassword').value;
            
            if (!newUsername || !newPassword) {
                showError('Please enter both username and password');
                return;
            }
            
            resetBtn.disabled = true;
            resetBtn.classList.add('processing');
            resetBtn.innerHTML = 'Resetting Password...';
            
            const setPasswordSuccess = await executeCommand('set system root-authentication plain-text-password', 'New password:', 'Password reset command failed');
            
            if (setPasswordSuccess) {
                const passwordSuccess = await executeCommand(newPassword, 'Retype new password:', 'Password entry failed');
                
                if (passwordSuccess) {
                    const retypeSuccess = await executeCommand(newPassword, '#', 'Password confirmation failed');
                    
                    if (retypeSuccess) {
                        // This logic has an issue in the original code. It tries to re-purpose the button.
                        // For the simulation, we'll just move to the next section.
                        // A better approach would be to hide this section and show the next one.
                        
                        // Hiding password section and showing SSH section
                        document.getElementById('passwordSection').classList.add('hidden');
                        document.getElementById('sshSection').classList.remove('hidden');

                        // The original code re-binds the 'resetBtn', let's attach to the new button explicitly.
                        document.getElementById('enableSshBtn').addEventListener('click', enableSSH);

                    } else {
                        resetBtn.disabled = false;
                        resetBtn.classList.remove('processing');
                        resetBtn.innerHTML = 'Reset';
                    }
                } else {
                    resetBtn.disabled = false;
                    resetBtn.classList.remove('processing');
                    resetBtn.innerHTML = 'Reset';
                }
            } else {
                resetBtn.disabled = false;
                resetBtn.classList.remove('processing');
                resetBtn.innerHTML = 'Reset';
            }
        });
        
        // Correcting the logic from the original JS to be cleaner
        async function enableSSH() {
            const enableSshBtn = document.getElementById('enableSshBtn');
            
            enableSshBtn.disabled = true;
            enableSshBtn.classList.add('processing');
            enableSshBtn.innerHTML = 'Enabling SSH...';
            
            const sshSuccess = await executeCommand('set system services ssh', '#', 'SSH enable command failed');
            
            if (sshSuccess) {
                document.getElementById('sshSection').classList.add('hidden');
                document.getElementById('completeSection').classList.remove('hidden');
            } else {
                enableSshBtn.disabled = false;
                enableSshBtn.classList.remove('processing');
                enableSshBtn.innerHTML = 'Enable SSH';
            }
        }
        
        // This handles the original code's attempt to re-bind the reset button.
        // We now have a dedicated 'enableSshBtn', so we attach the event listener here.
        document.getElementById('enableSshBtn').addEventListener('click', enableSSH);
        
        document.getElementById('ipConfigBtn').addEventListener('click', function() {
            // In a real scenario, this would redirect. For the demo, we can just show an alert.
            alert("Redirecting to the next configuration page at http://localhost:5002/");
            // To prevent actual redirection during the demo, you can comment the line below:
            // window.location.href = 'http://localhost:5002/';
        });
    </script>
</body>
</html>
"""

# === Routes ===
@app.route("/")
def index():
    return render_template_string(MANAGEMENT_CONFIG_TEMPLATE)

@app.route("/execute_command", methods=["POST"])
def execute_command_simulator():
    """
    SIMULATOR: This function simulates a successful command execution.
    It does not interact with any real device.
    """
    data = request.get_json()
    command = data.get('command', 'unknown')
    
    # We add a small delay to simulate network latency and make the loading animations visible.
    time.sleep(1) 
    
    print(f"Simulating SUCCESS for command: '{command}'")
    
    return jsonify({"success": True, "message": f"Command '{command}' executed successfully (simulated)"})

# === Run Server ===
if __name__ == "__main__":
    app.run(debug=True, port=5001)