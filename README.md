# JunOS Serial Launcher - Management Configuration

A professional web-based application for Juniper Networks device management with serial terminal access and management port configuration capabilities.

## Features

### Main Application (Port 5000)
- **Serial Port Management**: COM port detection and testing
- **PuTTY Integration**: Automatic terminal launch with configurable baud rates
- **Professional UI**: Juniper Networks-inspired design with green and white theme
- **Port Validation**: Prevents selection of in-use ports
- **Visual Feedback**: Real-time port status with color-coded indicators

### Management Configuration Module (Port 5001)
- **Device Login**: Secure authentication to Juniper devices
- **PuTTY Integration**: SSH connection to management interfaces
- **Configuration Mode**: Automatic entry into Junos configuration mode
- **State Management**: Progressive workflow with visual feedback
- **Professional Interface**: Consistent design language with main application

## Installation

1. **Install Python Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure PuTTY Path**:
   - Update `PUTTY_PATH` in both `extra.py` and `management_config.py`
   - Default: `C:\Users\DELL\Downloads\putty.exe`

3. **Configure Management IP**:
   - Update `MANAGEMENT_IP` in `management_config.py`
   - Default: `192.168.1.1`

## Usage

### Option 1: Use the Launcher (Recommended)
```bash
python launcher.py
```
This starts both applications simultaneously:
- Main Application: http://localhost:5000
- Management Config: http://localhost:5001

### Option 2: Run Applications Separately

**Main Application**:
```bash
python extra.py
```
Access at: http://localhost:5000

**Management Configuration**:
```bash
python management_config.py
```
Access at: http://localhost:5001

## Workflow

1. **Serial Connection Setup**:
   - Select available COM port
   - Configure baud rate
   - Launch PuTTY terminal

2. **Management Port Configuration**:
   - Click "Configure Management Port" button
   - Enter device credentials
   - Login to management interface
   - Enter configuration mode
   - Proceed to next configuration step

## Configuration

### PuTTY Settings
- Data Bits: 8
- Parity: None
- Stop Bits: 1
- Flow Control: None

### Management Interface
- Default IP: 192.168.1.1
- Protocol: SSH
- Authentication: Username/Password

## File Structure

```
junOS_GUI/
├── extra.py                 # Main serial launcher application
├── management_config.py     # Management port configuration module
├── launcher.py             # Dual application launcher
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── static/                # Static assets (auto-created)
    └── logo.png           # Juniper logo (auto-copied)
```

## Troubleshooting

### Common Issues

1. **PuTTY Path Not Found**:
   - Update `PUTTY_PATH` variable in both Python files
   - Ensure PuTTY is installed and accessible

2. **COM Port Access Denied**:
   - Run application as Administrator
   - Close other applications using the port
   - Check Windows Device Manager for port conflicts

3. **Management IP Unreachable**:
   - Verify network connectivity
   - Update `MANAGEMENT_IP` in `management_config.py`
   - Check firewall settings

4. **PyAutoGUI Issues**:
   - Ensure display is available
   - Run on physical machine (not headless)
   - Check screen resolution settings

### Dependencies

- **Flask**: Web framework for both applications
- **pyserial**: Serial port communication
- **pyautogui**: GUI automation for PuTTY integration

## Development

### Adding New Features

1. **Main Application**: Modify `extra.py`
2. **Management Config**: Modify `management_config.py`
3. **Integration**: Update launcher and routing as needed

### Customization

- **Colors**: Update CSS color variables in both templates
- **Branding**: Replace logo.png in static directory
- **Functionality**: Extend routes and JavaScript as required

## License

This project is developed for internal use with Juniper Networks devices.

## Support

For technical support or feature requests, please contact the development team.
