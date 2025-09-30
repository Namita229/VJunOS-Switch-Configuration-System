from flask import Flask, render_template_string

# === Flask App ===
app = Flask(__name__)

# === IP Configuration Template ===
IP_CONFIG_TEMPLATE = """
<!doctype html>
<html>
<head>
    <meta charset="utf-8">
    <title>IP Configuration - Switch Series Selection</title>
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
        
        .intro-section {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(8, 203, 0, 0.15);
            padding: 30px;
            border-radius: 16px;
            box-shadow: 0 8px 32px rgba(8, 203, 0, 0.08);
            margin-bottom: 30px;
            text-align: center;
        }
        
        .intro-text {
            color: #2c5234;
            font-size: 1.2rem;
            font-weight: 600;
            margin: 0;
        }
        
        .buttons-section {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(8, 203, 0, 0.15);
            padding: 40px;
            border-radius: 16px;
            box-shadow: 0 8px 32px rgba(8, 203, 0, 0.08);
            margin-bottom: 30px;
        }
        
        .button-container {
            display: flex;
            gap: 20px;
            justify-content: center;
            margin-bottom: 30px;
        }
        
        .series-btn {
            background: linear-gradient(135deg, #6c757d 0%, #5a6268 100%);
            color: #ffffff;
            border: none;
            padding: 20px 40px;
            border-radius: 12px;
            font-size: 18px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(108, 117, 125, 0.2);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            min-width: 180px;
        }
        
        .series-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(108, 117, 125, 0.25);
        }
        
        .series-btn.selected {
            background: linear-gradient(135deg, #007bff 0%, #0056b3 100%);
            box-shadow: 0 6px 20px rgba(0, 123, 255, 0.3);
            transform: translateY(-2px);
        }
        
        .info-display {
            background: rgba(248, 255, 248, 0.9);
            border: 1px solid rgba(8, 203, 0, 0.15);
            border-radius: 12px;
            padding: 25px;
            margin-top: 20px;
            display: none;
            animation: slideDownFade 0.4s ease;
        }
        
        .info-display.show {
            display: block;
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
        
        .info-text {
            color: #2c5234;
            font-size: 1rem;
            line-height: 1.6;
            margin: 0;
            text-align: justify;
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
            text-decoration: none;
            color: #ffffff;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>IP Configuration</h1>
        </div>
        
        <div class="intro-section">
            <p class="intro-text">Junos switches mainly come in two types:</p>
        </div>
        
        <div class="buttons-section">
            <div class="button-container">
                <button type="button" class="series-btn" id="exSeriesBtn" onclick="selectSeries('ex')">
                    EX Series
                </button>
                <button type="button" class="series-btn" id="qfxSeriesBtn" onclick="selectSeries('qfx')">
                    QFX Series
                </button>
            </div>
            
            <div class="info-display" id="exInfo">
                <p class="info-text">
                    The Juniper EX Series switches are designed for enterprise campus and branch networks, offering a range of models to suit different needs. For smaller setups, the EX2300 provides 12 to 24 Gigabit Ethernet ports with optional PoE and SFP uplinks, while the EX3300/EX3400 deliver 24 or 48 Gigabit ports with 10G uplinks and Virtual Chassis stacking for scalability. The EX4300 scales further with 24 or 48 ports of 1G (copper or fiber) and multiple 10G uplinks, making it suitable for aggregation layers. At the higher end, the EX4600 offers dense 10G port options with higher switching capacity, ideal for large campus cores or smaller data centers. All EX switches run Junos OS, support advanced Layer 2/3 features, QoS, and automation, ensuring secure, flexible, and reliable enterprise connectivity.
                </p>
            </div>
            
            <div class="info-display" id="qfxInfo">
                <p class="info-text">
                    The <strong>Juniper QFX Series</strong> are high-performance, data-center grade switches purpose-built for spine-leaf, top-of-rack, aggregation, or core deployments. They offer very low latency and very high throughput, support a broad set of Ethernet speeds (1G, 10G, 25G, 40G, 100G, and even 400G on some models) and include rich Layer-2 and Layer-3 feature sets, EVPN-VXLAN, MPLS, etc.<br><br>
                    
                    In terms of port density and design, the QFX family includes models from compact, fixed-configuration top-of-rack switches to very large modular chassis with dozens of slots/uplinks. They're built for scalability, with support for high availability, programmability, and fabric automation.
                </p>
            </div>
        </div>
        
        <div style="text-align: center;">
            <a href="http://localhost:5001/" class="back-btn">← Back to Management Config</a>
        </div>
    </div>

    <script>
        let selectedSeries = null;
        
        function selectSeries(series) {
            // Reset all buttons
            document.querySelectorAll('.series-btn').forEach(btn => {
                btn.classList.remove('selected');
            });
            
            // Hide all info displays
            document.querySelectorAll('.info-display').forEach(info => {
                info.classList.remove('show');
            });
            
            // Select current button and show corresponding info
            if (series === 'ex') {
                document.getElementById('exSeriesBtn').classList.add('selected');
                document.getElementById('exInfo').classList.add('show');
                selectedSeries = 'ex';
            } else if (series === 'qfx') {
                document.getElementById('qfxSeriesBtn').classList.add('selected');
                document.getElementById('qfxInfo').classList.add('show');
                selectedSeries = 'qfx';
            }
        }
    </script>
</body>
</html>
"""

# === Routes ===
@app.route("/")
def index():
    return render_template_string(IP_CONFIG_TEMPLATE)

# === Run Server ===
if __name__ == "__main__":
    app.run(debug=True, port=5002)