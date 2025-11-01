# Screen Clicker Automation

A Python script that monitors your screen at regular intervals and automatically clicks on predefined image templates when they appear. Perfect for automating repetitive tasks in applications, games, or workflows.

## Features

- **Template Matching**: Uses OpenCV template matching to find images on screen
- **Configurable Intervals**: Set custom monitoring intervals (in seconds)
- **Confidence Threshold**: Adjust detection sensitivity (0.0 to 1.0)
- **Screen Region Support**: Monitor specific areas of the screen
- **Multiple Click Types**: Left click, right click, or double click
- **Smooth Mouse Movement**: Natural cursor movement to avoid detection
- **Real-time Logging**: Timestamped output for monitoring activity

## Prerequisites

### System Requirements
- Linux (tested on Debian 12 + xcfe)
- Python 3.6+
- X11 display server

### Required System Packages
```bash
sudo apt-get update
sudo apt-get install scrot python3-tk python3-dev
```

## Installation

1. **Clone or download the project**
   ```bash
   cd /path/to/your/project
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install pyautogui opencv-python pillow numpy
   ```

4. **Alternative: Install from requirements.txt**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage
```bash
python3 clicker.py --template path/to/your/template.png --interval 5 --confidence 0.999 --click-type left
```

### Command Line Arguments

| Argument | Required | Default | Description |
|----------|----------|---------|-------------|
| `--template` | Yes | - | Path to the template image to search for |
| `--interval` | No | 5 | Monitoring interval in seconds |
| `--confidence` | No | 0.8 | Detection confidence threshold (0.0-1.0) |
| `--region` | No | - | Screen region: x y width height |
| `--click-type` | No | left | Mouse click type: left, right, double |

### Examples

**Example 1: Basic monitoring with high confidence**
```bash
python3 clicker.py --template proceed_while_running.png --interval 5 --confidence 0.999 --click-type left
```

**Example 2: Monitor specific screen region**
```bash
python3 clicker.py --template button.png --interval 3 --confidence 0.95 --region 100 200 300 400 --click-type double
```

**Example 3: Fast monitoring with right-click**
```bash
python3 clicker.py --template menu_item.png --interval 1 --confidence 0.85 --click-type right
```

## Creating Template Images

1. **Capture the target area**: Use screenshot tools to capture the exact image you want to detect
2. **Save as PNG**: Save the image in PNG format for best quality
3. **Keep it small**: Use the smallest possible area that uniquely identifies your target
4. **Test matching**: Run the script with your template to verify detection

### Tips for Good Templates
- Use high-contrast images
- Avoid dynamic content (animations, videos)
- Capture unique UI elements
- Test with different screen resolutions

## How It Works

1. **Screenshot Capture**: Takes a screenshot of the entire screen or specified region
2. **Template Matching**: Uses OpenCV to search for the template image
3. **Confidence Check**: Compares match confidence against threshold
4. **Mouse Action**: If found, moves mouse to center of template and clicks
5. **Loop**: Repeats at specified intervals until stopped

## Output Examples

```
Monitoring started at 21:15:30
Template: proceed_while_running.png
Interval: 5s
Confidence: 0.999
Press Ctrl+C to stop...
21:15:35 - Template found (Confidence: 0.998)
21:15:35 - left-click at (1250, 780)
21:15:40 - Not found (Best: 0.234)
21:15:45 - Template found (Confidence: 0.999)
21:15:45 - left-click at (1252, 782)

Monitoring stopped at 21:16:10
```

## Troubleshooting

### Common Issues

**Template not found**
- Check template image path and format
- Adjust confidence threshold (try lower values like 0.7-0.8)
- Verify template image is visible on screen
- Try different screen regions

**Permission errors**
- Ensure script has access to display
- Run with appropriate permissions if needed

**Performance issues**
- Increase monitoring interval for better performance
- Use screen regions to limit search area
- Close unnecessary applications

### Debug Mode
For troubleshooting, you can modify the script to always show confidence values:
```python
# In the main loop, change:
# if confidence > 0.5:  # Only output if somewhat close
if True:  # Always output confidence
    print(f"{datetime.now().strftime('%H:%M:%S')} - Not found (Best: {confidence:.3f})")
```

## Security Considerations

- This script controls your mouse and keyboard
- Only run with trusted template images
- Monitor the script while it's running
- Use in secure environments only

## License

This project is provided as-is for educational and automation purposes.

## Contributing

Feel free to submit issues and enhancement requests!
